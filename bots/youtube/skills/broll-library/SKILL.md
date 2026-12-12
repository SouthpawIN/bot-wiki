---
name: broll-library
description: Index b-roll once and place insets by rule, not by hand.
version: 1.0.0
author: Klerik
license: MIT
metadata:
  hermes:
    tags: [youtube, broll, ffprobe, insets, index, cutroom]
---

# B-roll library

`clip-assembly` step 6 says insets are "generated from templates, none
hand-placed" — but nothing said *which* clip goes over *which* segment, so in
practice a human browsed a folder. This skill closes that: a b-roll tree is
probed once into `broll.json`, and an inset is picked by a rule that is
reproducible, explainable, and refuses when it has nothing honest to offer.

Written by bot-wiki for Cutroom (2026-12-12), closing `broll-library` from
`bots/youtube/.system/queue.md`. Cutroom's owner declares it in its own Skills
table; until then it is reachable by path only.

## The one rule

**A gap is the answer, not a random clip.** If no clip's tags overlap a
segment's topic, the inset row is `null` with a reason and the tool exits 5. An
inset chosen to fill a hole is a worse edit than no inset — the viewer sees a
mismatch, and the next run cannot tell a deliberate choice from a coin flip.

## Input contract

```
broll/
  gameplay/   kart-drift-a.mp4  kart-drift-b.mp4      # directory names are tags
  desk/       setup-tour.mp4
  charts/     fit-matrix.mp4
  notes.txt                                            # not video, skipped
```

- Tags come from the **relative directory names** plus the **filename stem**,
  lowercased and split on `_ - . /` and spaces. Stop words (`the`, `clip`,
  `broll`, `raw`, …) and bare numbers are dropped. No tags derived → `untagged`.
- Only `.mp4 .mkv .mov .webm .m4v` are indexed; hidden directories are skipped.
- A clip shorter than **1.0 s** is skipped with a line on stderr — too short to
  be an inset, and silently indexing it would place a one-frame flash.
- Paths in `broll.json` are **relative to the root**: the index is portable
  between the container and omarchy, and does not leak a home directory.

Seven tags are enough to start: `gameplay`, `desk`, `charts`, `discord`,
`outdoors`, `reaction`, `broll`. Tags are a vocabulary, not a taxonomy — adding
a tenth is a decision, not a habit.

## Procedure

1. **Index once per session, not per render.** The tree changes when clips are
   added, not when a video is cut:
   ```bash
   python3 bots/youtube/skills/broll-library/scripts/broll_index.py \
     index /opt/data/media/broll --out /opt/data/media/work/<session>/broll.json
   ```
   Run it twice on the same tree and the two files are byte-identical, so a
   changed `sha256` means the tree changed.

2. **Select from the ranked `segments.json`** `rant-segmentation` produced —
   the same file `clip-assembly` builds its EDL from, in the same order, so
   `insets.json` row *i* is segment *i*:
   ```bash
   python3 .../broll_index.py select broll.json segments.json \
     --out insets.json --clip-seconds 4.0 --lead 1.5
   ```

3. **Read the exit code before the file** (table below). Exit 5 is the normal
   state of a thin library: add clips under the missing tags, re-index, re-run.
   Never hand-edit a `null` row into a clip.

4. **Apply the windows in the EDL.** Each row carries `start` (segment start +
   `--lead`), `in`/`out` on the clip, and `reuse`. The inset is trimmed from the
   clip head — never from its middle, because a mid-clip cut on arbitrary b-roll
   lands on motion blur.

5. **Cap it at one inset per segment** (the tool does), and drop insets from any
   segment the ranking marks as a hook: the first 8 s are for the face, not for
   a different clip.

6. **Cite the library in the render report**: `placed/total`, gaps and their
   tags, reused clips. `clip-assembly` step 8 asks for one line; this is it.

## Failure table

| Exit | Meaning | Action |
|---|---|---|
| 0 | Every segment matched, distinct clips until the pool ran out | Build the EDL |
| 2 | Nothing indexable under the root (empty, or every clip < 1 s) | Wrong path, or the library really is empty — do not proceed with "no insets" silently |
| 3 | Root missing, `broll.json` absent, or a clip ffprobe cannot read | Fix or remove that clip; nothing was written |
| 4 | `segments.json` malformed (no numeric `start`/`end`, no `topic`) | Fix the segmenter's output, not this tool |
| 5 | Insets written, at least one segment has no honest match | Add clips under the missing tags, or accept the gap in the render report |

Reuse is not a failure: with 2 matching clips and 5 segments, rows 3–5 carry
`"reuse": true` and exit stays 0. The flag is what lets the reviewer see the
pool was thinner than the cut.

## Proof it runs (2026-12-12, synthetic)

Seven controls on generated `testsrc` clips — no real footage, no operator
media, nothing downloaded. Script `sha256 9e6ce2b9…`.

- 4 clips (one with audio) across `gameplay/`, `desk/`, `charts/`, plus a 0.5 s
  clip and a `notes.txt` → indexed 4, skipped the short clip with a stderr line,
  exit 0; **second run byte-identical** (`broll.json` `sha256 6fb02b90…`).
- 3 matching segments → `3/3 placed`, the two `gameplay` segments got *different*
  clips (`reuse: false` both), exit 0; repeat run byte-identical
  (`insets.json` `sha256 d9b48981…`).
- 4 segments, one `off-topic chatter` → `3/4 placed`, row 4 `clip: null`,
  `reason: "no tag match"`, **exit 5** — the refusal is the feature.
- 5 segments over 2 matching clips → `5/5 placed`, 3 rows `reuse: true`, exit 0.
- A 2.0 s segment (shorter than `--lead` + 1 s) → `clip: null`,
  `reason: "segment too short for an inset"`, exit 5.
- Empty directory → exit 2, no file written.
- `broken.mp4` holding the text `not a movie` → exit 3 naming
  `moov atom not found`, no file written.
- Segment with no `end` → exit 4, no file written.

A run that prints "nothing matched" *because ffprobe failed* would be this tool
lying; that is why the unreadable-clip case writes nothing and exits 3 rather
than falling through to an empty library.

## Never

- Never invent a tag for a clip it could not probe, and never let a failed probe
  become an empty library.
- Never place third-party footage: the `clip-assembly` hold point (<20 s per
  source, transformed by commentary) applies to b-roll too. A clip of unknown
  provenance stays out of `broll/`.
- Never use b-roll of a person's face from someone else's stream; flag it for
  the operator instead. `[[CONFIRM]]` beats a takedown.
- Never publish. This skill writes two JSON files; `package-and-chapters` hands
  the result to the operator.

## Script

Shipped at `bots/youtube/skills/broll-library/scripts/broll_index.py`
(`sha256 9e6ce2b9…`) and reproduced verbatim below, so the skill works from the
published copy alone. Standard library only; it shells out to `ffprobe`, which
`clip-assembly` already requires. The shipped file re-indexed the proof tree to
the identical `broll.json` (`sha256 6fb02b90…`), not just the `$TMPDIR` copy.

```python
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
```
