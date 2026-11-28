"""The fixed 6-prompt eval for `engine-watch` (bots/ai-daw/loops/engine-watch.md).

Why this exists: the loop says "run the 6-prompt fixed eval and append a row
with scores". That sentence was blocked on a harness that did not exist, so no
run could ever happen. This file is the harness: a frozen prompt set
(`prompts.json`), one render per prompt through an adapter in
`daw/adapters/`, and an objective measurement of what came back.

It does not score musicality. Nothing in a file can hear; the two subjective
columns are emitted as `null` and stay `null` until a human fills a scores
file. A run that rendered every prompt is `unscored`, never `pass`.

    python3 bots/ai-daw/eval/harness.py --engine dryrun --out last-run.json

Exit codes: 0 every prompt rendered, 2 unknown engine, 3 engine unavailable,
4 a render failed, 5 bad prompt set.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
PLUGIN = HERE.parent / "plugin"
sys.path.insert(0, str(PLUGIN))

HARNESS_VERSION = 1
PROMPT_FILE = HERE / "prompts.json"


# ---------------------------------------------------------------- prompt set

def load_prompts(path: Path = PROMPT_FILE) -> dict[str, Any]:
    """Load and validate the frozen prompt set; hash it so runs are comparable."""
    data = json.loads(path.read_text())
    prompts = data.get("prompts") or []
    if len(prompts) != 6:
        raise ValueError(f"{path.name} must hold exactly 6 prompts, found {len(prompts)}")
    seen = set()
    for row in prompts:
        for key in ("id", "instrument", "duration_s", "prompt"):
            if key not in row:
                raise ValueError(f"prompt {row.get('id', '?')} is missing {key!r}")
        if row["id"] in seen:
            raise ValueError(f"duplicate prompt id {row['id']!r}")
        seen.add(row["id"])
    canonical = json.dumps(prompts, sort_keys=True, separators=(",", ":"))
    data["prompt_set_sha256"] = hashlib.sha256(canonical.encode()).hexdigest()
    return data


# ---------------------------------------------------------------- measuring

def _run(cmd: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, capture_output=True, text=True)


def measure(path: Path) -> dict[str, Any]:
    """Objective metrics from ffprobe/ffmpeg. No model, no judgement."""
    if not path.exists() or path.stat().st_size == 0:
        return {"present": False, "bytes": 0}
    probe = _run(["ffprobe", "-v", "error", "-show_entries",
                  "format=duration:stream=sample_rate,channels", "-of", "json", str(path)])
    metrics: dict[str, Any] = {"present": True, "bytes": path.stat().st_size}
    if probe.returncode == 0:
        info = json.loads(probe.stdout or "{}")
        streams = info.get("streams") or [{}]
        metrics["rendered_s"] = round(float(info.get("format", {}).get("duration") or 0.0), 3)
        metrics["sample_rate"] = int(streams[0].get("sample_rate") or 0)
        metrics["channels"] = int(streams[0].get("channels") or 0)
    levels = _run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path),
                   "-af", "astats=metadata=1:reset=0", "-f", "null", "-"])
    peak = rms = None
    for line in levels.stderr.splitlines():
        # ffmpeg prefixes filter output with "[Parsed_astats_0 @ 0x...] "; the
        # "Overall" block comes last, so keeping the last match reads the whole file.
        msg = line.rsplit("] ", 1)[-1].strip()
        if msg.startswith("Peak level dB:"):
            peak = msg.split(":", 1)[1].strip()
        elif msg.startswith("RMS level dB:"):
            rms = msg.split(":", 1)[1].strip()

    def _num(raw: str | None) -> float | None:
        if raw is None:
            return None
        if raw.lower().endswith("inf"):
            return -140.0 if raw.startswith("-") else 0.0
        try:
            return round(float(raw), 2)
        except ValueError:
            return None
    metrics["peak_dbfs"] = _num(peak)
    metrics["rms_dbfs"] = _num(rms)
    metrics["silent"] = metrics["rms_dbfs"] is not None and metrics["rms_dbfs"] < -60.0
    metrics["clipped"] = metrics["peak_dbfs"] is not None and metrics["peak_dbfs"] > -0.1
    return metrics


# ---------------------------------------------------------------- one run

def evaluate(engine: Any, prompt_set: dict[str, Any], workdir: Path, *,
             max_duration: float | None = None, timings: bool = False) -> dict[str, Any]:
    """Render every prompt through one adapter and record what came back."""
    caps = engine.capabilities()
    workdir.mkdir(parents=True, exist_ok=True)
    rows: list[dict[str, Any]] = []
    for item in prompt_set["prompts"]:
        want = float(item["duration_s"])
        clamped = min(want, float(caps.duration_s))
        if max_duration is not None:
            clamped = min(clamped, float(max_duration))
        out = workdir / f"{item['id']}.wav"
        started = time.monotonic()
        artifact = engine.generate({
            "prompt": item["prompt"], "instrument": item["instrument"],
            "duration_s": clamped, "output": str(out), "seed": 0,
        })
        elapsed = round(time.monotonic() - started, 3)
        metrics = measure(Path(artifact.audio_paths[0])) if artifact.audio_paths else {"present": False}
        rows.append({
            "id": item["id"],
            "prompt": item["prompt"],
            "instrument": item["instrument"],
            "requested_s": clamped,
            "clamped_from_s": want if clamped != want else None,
            "ok": bool(artifact.ok) and metrics.get("present", False),
            "error": artifact.error,
            "hint": artifact.hint,
            "audio_sha256": (hashlib.sha256(Path(artifact.audio_paths[0]).read_bytes()).hexdigest()
                             if artifact.audio_paths and Path(artifact.audio_paths[0]).exists() else None),
            "metrics": metrics,
            # Subjective, and honestly empty until a human fills a scores file.
            "scores": {"adherence": None, "musicality": None, "notes": ""},
            "elapsed_s": elapsed if timings else None,
        })
    rendered = sum(1 for row in rows if row["ok"])
    return {
        "harness_version": HARNESS_VERSION,
        "prompt_set_sha256": prompt_set["prompt_set_sha256"],
        "engine": engine.name,
        "model": engine.model,
        "capabilities": {
            "duration_s": caps.duration_s, "vocals": caps.vocals, "stems": caps.stems,
            "bpm_key_conditioning": caps.bpm_key_conditioning, "local": caps.local,
            "license": caps.license,
        },
        "summary": {
            "prompts": len(rows),
            "rendered": rendered,
            "failed": len(rows) - rendered,
            "scored": 0,
            "verdict": "unscored - human listen required" if rendered else "failed",
        },
        "rows": rows,
    }


def apply_scores(result: dict[str, Any], scores_path: Path) -> dict[str, Any]:
    """Fill the two subjective columns from a human-authored scores file."""
    given = {row["id"]: row for row in json.loads(scores_path.read_text()).get("scores", [])}
    scored = 0
    for row in result["rows"]:
        entry = given.get(row["id"])
        if not entry:
            continue
        for key in ("adherence", "musicality"):
            if entry.get(key) is not None:
                row["scores"][key] = entry[key]
        row["scores"]["notes"] = entry.get("notes", "")
        if row["scores"]["adherence"] is not None or row["scores"]["musicality"] is not None:
            scored += 1
    result["summary"]["scored"] = scored
    result["summary"]["verdict"] = ("scored" if scored == len(result["rows"])
                                    else "partially scored - human listen required")
    return result


# ---------------------------------------------------------------- CLI

def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Fixed 6-prompt engine eval.")
    parser.add_argument("--engine", default="dryrun", help="adapter name, or auto")
    parser.add_argument("--prompts", type=Path, default=PROMPT_FILE)
    parser.add_argument("--out", type=Path, default=None, help="write the run JSON here")
    parser.add_argument("--workdir", type=Path, default=None, help="where wavs go")
    parser.add_argument("--scores", type=Path, default=None, help="human scores to merge")
    parser.add_argument("--max-duration", type=float, default=None, help="smoke-test clamp, seconds")
    parser.add_argument("--timings", action="store_true", help="include wall-clock (breaks byte-identity)")
    args = parser.parse_args(argv)

    from daw.adapters import availability, known, resolve, select  # noqa: E402

    try:
        prompt_set = load_prompts(args.prompts)
    except (ValueError, OSError) as exc:
        print(f"prompt set rejected: {exc}", file=sys.stderr)
        return 5

    workdir = args.workdir or (HERE / "renders")
    try:
        if args.engine == "auto":
            engine, skipped = select("auto")
            for name, reason in skipped.items():
                print(f"skipped {name}: {reason}", file=sys.stderr)
        else:
            engine = resolve(args.engine)
    except KeyError as exc:
        print(json.dumps({"ok": False, "error": str(exc.args[0])}), file=sys.stderr)
        return 2

    ok, reason = availability(engine)
    if not ok:
        print(json.dumps({"ok": False, "engine": engine.name, "unavailable": reason,
                          "hint": engine.install_hint}), file=sys.stderr)
        return 3

    result = evaluate(engine, prompt_set, workdir,
                      max_duration=args.max_duration, timings=args.timings)
    if args.scores:
        result = apply_scores(result, args.scores)
    payload = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(payload)
        print(f"{args.out}: {result['summary']}", file=sys.stderr)
    else:
        sys.stdout.write(payload)
    if result["summary"]["rendered"] == 0:
        return 4
    return 0 if result["summary"]["failed"] == 0 else 4


if __name__ == "__main__":
    raise SystemExit(main())
