#!/usr/bin/env python3
"""Ingest stage for Cutroom: new recordings in, remuxed sessions + a ledger out.

`nightly-ingest` step 1 says "run Cutroom's ingest for any new file in
`/opt/data/media/incoming/`". This is that step, and nothing more: no
transcription (needs whisper weights), no segmentation, no rendering. What it
does own is the part that must never lie about itself:

- a file is *new* only if its bytes are new (sha256 against the ledger), so a
  renamed or re-copied recording is not ingested twice and a re-run over the
  same directory writes nothing;
- a file that cannot be read is *refused* (exit 4, named), never counted as a
  clean run — a zero-byte file and a text file with a `.mp4` name are the two
  shapes a broken OBS write takes;
- the loop's own stop condition is enforced before any work: free space under
  the floor exits 5 and writes nothing, not even the ledger.

The source directory is an argument with the loop's default, so the operator's
unconfirmed OBS path gates one input rather than the procedure.

Usage:
    python ingest.py [incoming] [--work-dir DIR] [--ledger PATH]
                     [--min-free-gb N] [--now ISO8601] [--json]

Exit codes: 0 all candidates handled (including "nothing new"); 2 usage;
3 missing/unreadable directory or ledger; 4 at least one file refused;
5 free space under the floor (nothing written).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

DEFAULT_INCOMING = "/opt/data/media/incoming"
DEFAULT_MIN_FREE_GB = 40.0
LEDGER_NAME = "ingest_ledger.json"

# Extensions OBS and a phone/desktop recorder actually produce. Anything else in
# the directory (.json, .md, .edl, thumbnails) is a sidecar and is ignored, not
# refused — the queue is "new recordings", not "any file".
MEDIA_EXT = {
    ".mkv", ".mp4", ".mov", ".webm", ".m4v", ".avi", ".flv", ".ts",
    ".m4a", ".wav", ".flac", ".ogg", ".opus", ".mp3",
}


class IngestError(RuntimeError):
    """A refusal that must reach the caller as a named failure, not a traceback."""


def sha256_file(path: Path, chunk: int = 1 << 20) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for block in iter(lambda: handle.read(chunk), b""):
            digest.update(block)
    return digest.hexdigest()


def free_gb(path: Path) -> float:
    """Free space on the filesystem holding `path` (its nearest existing parent)."""
    probe = path
    while not probe.exists() and probe != probe.parent:
        probe = probe.parent
    return shutil.disk_usage(probe).free / (1024 ** 3)


def candidates(incoming: Path) -> list[Path]:
    """Media files in `incoming`, sorted, hidden files skipped."""
    found = [
        entry for entry in incoming.iterdir()
        if entry.is_file()
        and not entry.name.startswith(".")
        and entry.suffix.lower() in MEDIA_EXT
    ]
    return sorted(found, key=lambda p: p.name)


def probe_duration(path: Path) -> float:
    """Duration in seconds via ffprobe; raises IngestError when the file is unreadable."""
    result = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", str(path)],
        capture_output=True, text=True,
    )
    if result.returncode != 0:
        detail = (result.stderr.strip().splitlines() or ["ffprobe failed"])[-1]
        raise IngestError(detail)
    try:
        return round(float(result.stdout.strip()), 3)
    except ValueError as exc:
        raise IngestError(f"no duration in ffprobe output for {path.name}") from exc


def remux(source: Path, work_dir: Path, sha: str) -> Path:
    """Stream-copy the recording into the working tree, keyed on content.

    Keyed on the hash rather than the name so two recordings that share a name
    (OBS reuses them) cannot overwrite each other, and a re-run reuses the copy
    instead of re-muxing it.
    """
    sessions = work_dir / "sessions"
    sessions.mkdir(parents=True, exist_ok=True)
    target = sessions / f"{source.stem}-{sha[:8]}.mkv"
    if target.exists() and target.stat().st_size > 0:
        return target
    partial = target.with_name(f"{target.stem}.part{target.suffix}")
    result = subprocess.run(
        ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(source),
         "-map", "0", "-c", "copy", "-f", "matroska", str(partial)],
        capture_output=True, text=True,
    )
    if result.returncode != 0 or not partial.exists() or partial.stat().st_size == 0:
        partial.unlink(missing_ok=True)
        detail = (result.stderr.strip().splitlines() or ["remux produced no file"])[-1]
        raise IngestError(detail)
    partial.replace(target)
    return target


def load_ledger(path: Path) -> dict:
    if not path.exists():
        return {"version": 1, "sessions": []}
    try:
        state = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise IngestError(f"ledger {path} is unreadable: {exc}") from exc
    if not isinstance(state, dict) or not isinstance(state.get("sessions"), list):
        raise IngestError(f"ledger {path} is not an ingest ledger (no 'sessions' list)")
    return state


def save_ledger(path: Path, state: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    partial = path.with_suffix(path.suffix + ".part")
    partial.write_text(json.dumps(state, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    partial.replace(path)


def ingest(
    incoming: Path,
    *,
    work_dir: Path,
    ledger_path: Path,
    min_free_gb: float = DEFAULT_MIN_FREE_GB,
    now: str | None = None,
) -> dict:
    """Ingest new recordings. Returns the summary; raises IngestError for a hard stop.

    A per-file refusal is collected in `refused`, not raised, so one bad file
    does not hide the good ones — but any refusal makes the run non-clean (exit 4).
    """
    if not incoming.is_dir():
        raise IngestError(f"incoming directory {incoming} does not exist")

    have = free_gb(work_dir)
    if have < min_free_gb:
        raise IngestError(
            f"free space {have:.1f} GiB is under the {min_free_gb:g} GiB floor; "
            "nothing ingested (the loop's stop condition)"
        )

    state = load_ledger(ledger_path)
    seen = {row.get("sha256") for row in state["sessions"]}
    stamp = now or datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    summary = {"incoming": str(incoming), "new": [], "already_ingested": [],
               "refused": [], "free_gb": round(have, 1)}
    added = False

    for source in candidates(incoming):
        try:
            size = source.stat().st_size
            if size == 0:
                raise IngestError("zero-byte file (an interrupted write, not a recording)")
            sha = sha256_file(source)
            if sha in seen:
                summary["already_ingested"].append({"source": source.name, "sha256": sha})
                continue
            duration = probe_duration(source)
            target = remux(source, work_dir, sha)
        except IngestError as exc:
            summary["refused"].append({"source": source.name, "error": str(exc)})
            continue
        except OSError as exc:
            summary["refused"].append({"source": source.name, "error": f"unreadable: {exc}"})
            continue

        row = {
            "source": source.name,
            "sha256": sha,
            "bytes": size,
            "duration_s": duration,
            "remuxed": str(target.relative_to(work_dir)),
            "ingested_at": stamp,
        }
        state["sessions"].append(row)
        seen.add(sha)
        summary["new"].append(row)
        added = True

    # The loop's rule: nothing new, nothing written.
    if added:
        state["sessions"].sort(key=lambda row: (row["source"], row["sha256"]))
        save_ledger(ledger_path, state)

    summary["counts"] = {
        "new": len(summary["new"]),
        "already_ingested": len(summary["already_ingested"]),
        "refused": len(summary["refused"]),
    }
    summary["hours_ingested"] = round(sum(row["duration_s"] for row in summary["new"]) / 3600, 3)
    summary["next"] = "transcribe each new remuxed session, then rant-segmentation"
    return summary


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Cutroom ingest: new recordings -> remuxed sessions + ledger")
    parser.add_argument("incoming", nargs="?", default=DEFAULT_INCOMING)
    parser.add_argument("--work-dir", default="work")
    parser.add_argument("--ledger", default=None)
    parser.add_argument("--min-free-gb", type=float, default=DEFAULT_MIN_FREE_GB)
    parser.add_argument("--now", default=None, help="pin ingested_at, for a byte-identical repeat")
    parser.add_argument("--json", action="store_true", help="print the summary as JSON (default)")
    args = parser.parse_args(argv)

    work_dir = Path(args.work_dir).expanduser().resolve()
    ledger_path = Path(args.ledger).expanduser() if args.ledger else work_dir / LEDGER_NAME
    try:
        summary = ingest(
            Path(args.incoming).expanduser(),
            work_dir=work_dir,
            ledger_path=ledger_path,
            min_free_gb=args.min_free_gb,
            now=args.now,
        )
    except IngestError as exc:
        print(f"REFUSED: {exc}", file=sys.stderr)
        return 5 if "floor" in str(exc) else 3

    print(json.dumps(summary, indent=2, sort_keys=True))
    return 4 if summary["refused"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
