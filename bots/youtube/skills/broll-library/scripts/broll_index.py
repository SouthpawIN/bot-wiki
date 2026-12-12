#!/usr/bin/env python3
"""Index a b-roll directory and place insets into segments by rule.

Two modes, both deterministic (sorted input, no clocks, no absolute host paths
beyond the one you passed in):

    broll_index.py index  BROLL_ROOT --out broll.json
    broll_index.py select broll.json segments.json --out insets.json

Exit codes
  0  done, every segment has a matching clip
  2  nothing indexable under BROLL_ROOT (no video files)
  3  an input is missing, or a clip cannot be probed (no output written)
  4  segments.json is malformed (a segment without start/end/topic)
  5  insets written, but at least one segment had no matching clip

Standard library only; shells out to ffprobe. Never guesses a tag for a clip it
could not probe, and never fills an unmatched segment with a random clip: a gap
in the inset list is the honest answer and exit 5 says so.
"""

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

VIDEO_EXT = {".mp4", ".mkv", ".mov", ".webm", ".m4v"}
STOP = {"the", "a", "an", "and", "of", "to", "in", "on", "with", "for", "clip",
        "broll", "b-roll", "raw", "export"}


def die(code, msg):
    print(f"broll: {msg}", file=sys.stderr)
    raise SystemExit(code)


def probe(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-print_format", "json",
         "-show_format", "-show_streams", str(path)],
        capture_output=True, text=True)
    if out.returncode != 0:
        return None, out.stderr.strip() or f"ffprobe failed on {path}"
    try:
        data = json.loads(out.stdout)
        video = next(s for s in data["streams"] if s["codec_type"] == "video")
        duration = float(data["format"]["duration"])
    except (ValueError, KeyError, StopIteration):
        return None, f"no video stream or no duration in {path}"
    fps = None
    rate = video.get("avg_frame_rate") or ""
    num, _, den = rate.partition("/")
    try:
        if float(den or 1):
            fps = round(float(num) / float(den or 1), 3)
    except ValueError:
        fps = None
    return {
        "duration": round(duration, 3),
        "width": video.get("width"),
        "height": video.get("height"),
        "fps": fps,
        "has_audio": any(s["codec_type"] == "audio" for s in data["streams"]),
    }, None


def tokens(text):
    parts = re.split(r"[\s_\-./]+", text.lower())
    return {p for p in parts if p and p not in STOP and not p.isdigit()}


def tags_for(root, path):
    rel = path.relative_to(root)
    tags = set()
    for part in rel.parts[:-1]:
        tags |= tokens(part)
    tags |= tokens(path.stem)
    return sorted(tags) or ["untagged"]


def cmd_index(args):
    root = Path(args.root)
    if not root.is_dir():
        die(3, f"b-roll root {root} is not a directory")
    files = sorted(p for p in root.rglob("*")
                   if p.is_file() and p.suffix.lower() in VIDEO_EXT
                   and not any(part.startswith(".") for part in p.parts))
    if not files:
        die(2, f"no {'/'.join(sorted(VIDEO_EXT))} files under {root}")
    clips = []
    for path in files:
        meta, err = probe(path)
        if meta is None:
            die(3, f"{path}: {err}")
        if meta["duration"] < 1.0:
            print(f"broll: skipping {path} — {meta['duration']}s is below the 1s minimum",
                  file=sys.stderr)
            continue
        clips.append({"path": path.relative_to(root).as_posix(),
                      "tags": tags_for(root, path), **meta})
    if not clips:
        die(2, f"every clip under {root} was shorter than 1s")
    doc = {"root": root.name, "clip_count": len(clips), "clips": clips}
    Path(args.out).write_text(json.dumps(doc, indent=2, sort_keys=True) + "\n",
                              encoding="utf-8")
    print(f"broll: indexed {len(clips)} clips -> {args.out}")
    return 0


def load_segments(path):
    try:
        doc = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        die(4, f"cannot read {path}: {exc}")
    segs = doc.get("segments") if isinstance(doc, dict) else None
    if not isinstance(segs, list) or not segs:
        die(4, f"{path}: no segments list")
    for i, seg in enumerate(segs):
        if not isinstance(seg, dict):
            die(4, f"{path}: segment {i} is not an object")
        for key in ("start", "end"):
            if not isinstance(seg.get(key), (int, float)):
                die(4, f"{path}: segment {i} has no numeric {key}")
        if not isinstance(seg.get("topic"), str) or not seg["topic"].strip():
            die(4, f"{path}: segment {i} has no topic")
        if seg["end"] <= seg["start"]:
            die(4, f"{path}: segment {i} ends before it starts")
    return segs


def cmd_select(args):
    lib = Path(args.broll)
    seg_path = Path(args.segments)
    if not lib.is_file():
        die(3, f"{lib} does not exist — run `index` first")
    try:
        clips = json.loads(lib.read_text(encoding="utf-8"))["clips"]
    except (OSError, ValueError, KeyError) as exc:
        die(3, f"cannot read {lib}: {exc}")
    if not clips:
        die(2, f"{lib} holds no clips")
    segs = load_segments(seg_path)

    used = {c["path"]: 0 for c in clips}
    insets, gaps = [], 0
    for i, seg in enumerate(segs):
        want = tokens(seg["topic"])
        scored = []
        for clip in clips:
            score = len(want & set(clip["tags"]))
            if score:
                scored.append((-score, used[clip["path"]], clip["path"], clip))
        if not scored:
            gaps += 1
            insets.append({"segment": i, "start": round(seg["start"], 3),
                           "topic": seg["topic"], "clip": None,
                           "reason": "no tag match"})
            continue
        scored.sort(key=lambda row: (row[0], row[1], row[2]))
        clip = scored[0][3]
        length = min(args.clip_seconds, clip["duration"],
                     max(1.0, (seg["end"] - seg["start"]) * 0.25))
        if length < 1.0 or seg["end"] - seg["start"] < args.lead + 1.0:
            gaps += 1
            insets.append({"segment": i, "start": round(seg["start"], 3),
                           "topic": seg["topic"], "clip": None,
                           "reason": "segment too short for an inset"})
            continue
        begin = round(seg["start"] + args.lead, 3)
        insets.append({"segment": i, "start": begin, "topic": seg["topic"],
                       "clip": clip["path"],
                       "in": 0.0, "out": round(length, 3),
                       "reuse": used[clip["path"]] > 0})
        used[clip["path"]] += 1

    doc = {"segments": len(segs), "placed": len(segs) - gaps, "gaps": gaps,
           "insets": insets}
    Path(args.out).write_text(json.dumps(doc, indent=2, sort_keys=True) + "\n",
                              encoding="utf-8")
    print(f"broll: {len(segs) - gaps}/{len(segs)} segments placed -> {args.out}")
    if gaps:
        print(f"broll: {gaps} segment(s) left without an inset — add clips under "
              f"the missing tags, do not hand-pick one", file=sys.stderr)
        return 5
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(prog="broll_index.py", description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    pi = sub.add_parser("index", help="probe a b-roll tree into broll.json")
    pi.add_argument("root")
    pi.add_argument("--out", default="broll.json")
    pi.set_defaults(func=cmd_index)
    ps = sub.add_parser("select", help="place insets for segments.json")
    ps.add_argument("broll")
    ps.add_argument("segments")
    ps.add_argument("--out", default="insets.json")
    ps.add_argument("--clip-seconds", type=float, default=4.0)
    ps.add_argument("--lead", type=float, default=1.5)
    ps.set_defaults(func=cmd_select)
    args = ap.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
