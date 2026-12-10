---
name: interview-prep
description: Turn a posting and the evidence ledger into an interview brief.
version: 1.0.0
author: Klerik
license: MIT
metadata:
  hermes:
    tags: [resume, interview, evidence, ledger, private-profile]
---

# Interview prep

A brief, not a script. This skill takes the one posting the client actually
applied to and the evidence ledger Folio already generated, and produces an
**interview brief**: the questions that posting implies, the ledger line that
answers each one, the questions that have no defensible answer yet, the claims
not to make, and the questions to ask back. It writes one file and rehearses
nothing the client cannot defend.

Written by bot-wiki for Folio (2026-12-10), before the first live interview this
row named — the missing interview gates which posting is read, not whether the
procedure can be written and proved. Folio's owner declares it in its own Skills
table.

## The one rule

**Every question cites a posting phrase; every answer cites a ledger line.** A
question without a posting phrase is invented, and an interviewer notices. An
answer without a ledger line is a bluff, and the client is the one sitting in the
room when it fails. The script refuses both rather than dressing them up.

## Input contract

One sidecar per interview, private, never committed:
`$HERMES_PRIVATE/resume/prep/YYYY-MM-DD_<employer-slug>.md`.

```markdown
---
employer: <as the posting names it>
role: <as the posting names it>
stage: first interview          # or: second, panel, working interview
format: phone screen, 30 minutes
posting: postings/YYYY-MM-DD_<employer-slug>.txt
interview_date: 2026-12-12      # omit until the employer confirms a time
---

## Questions

- "<the question, in an interviewer's voice>" | why: <exact phrase from the posting> | anchor: 42 | gap: no

## Ask them

- <a question whose answer the client would actually use>
```

Rules for that sidecar:

- `why` is **copied** from the posting, character for character. The script
  rejects a phrase the posting does not contain, so an invented premise cannot
  survive the run.
- `anchor` is the number in the ledger's `- (NNN) text` line — the source
  résumé line, not a bullet count and not a role number. Regenerate the ledger
  with `resume.py ledger` rather than editing it; the anchors are its numbers.
- `gap: yes` marks a question the client genuinely cannot answer. The script
  also treats an anchor whose text still carries `[[CONFIRM` as a gap without
  being asked, so a missing metric cannot become a rehearsed one.

## Procedure

1. **Load the private profile first.** No profile → generic mode: explain what an
   interview brief contains and stop. Nothing is written outside the private path.
2. **File the posting verbatim** in `postings/` (`role-tailor` step 1). Do this
   2–3 days before the interview, not the week the application went out: a brief
   for an interview that moved is a brief nobody reads.
3. **Regenerate the ledger** (`resume.py ledger`) so the anchors are current. A
   brief anchored to a stale ledger cites lines that no longer exist.
4. **Read the posting for what it repeats.** Five to eight requirements, in the
   employer's own words. One question each, phrased the way a hiring manager
   asks it. Do not write a question the posting does not support — interest is
   not evidence, and neither is a generic "tell me about yourself".
5. **Write the sidecar** above, then run the planner (script below saved to
   `$HERMES_PRIVATE/resume/bin/interview_prep.py`):

   ```bash
   python3 "$HERMES_PRIVATE/resume/bin/interview_prep.py" \
     "$HERMES_PRIVATE/resume/prep/2026-12-10_<employer>.md" \
     --ledger "$HERMES_PRIVATE/resume/ledger.md" \
     --out "$HERMES_PRIVATE/resume/prep" --today 2026-12-10
   ```

6. **Read the exit code before the brief.** A refusal is the script working: fix
   the sidecar, do not work around it.
7. **Deliver the brief and the gap list.** If any question is an honest gap, the
   message to the client names those facts first — they are the ones to close
   from a document the client still has, before the call, not to improvise in it.
8. **Inject one line**: employer, role, stage, date, defensible/gap counts, and
   what the operator must confirm. The bot contacts nobody.

## Failure table

| Exit | Meaning | Action |
|---|---|---|
| 0 | Brief written, every question anchored to a sourced line | Rehearse the anchors |
| 2 | No ledger bullets, or no `## Questions` | Regenerate the ledger / write the questions |
| 3 | A required field or file is missing or empty | The posting and the posting phrase supply it — paste it, do not paraphrase |
| 4 | A citation that does not exist (ledger line, or posting phrase) | Re-anchor to a real line, or quote the posting's actual words |
| 5 | Brief written, at least one question has no defensible evidence | Close the gap from a client document or answer it honestly; never estimate live |

Exit 5 is deliberately not 0: a brief whose key question has no answer is not a
finished brief, and a run that prints "ready" over a gap has hidden the one thing
the client needed to know.

## Proof it runs (2026-12-10, synthetic)

Six controls on a synthetic posting and a synthetic two-bullet ledger — no client
facts, no real employer:

- three defensible questions → brief written, exit 0, `sha256 617c554419ac…`;
- identical second run with `--today` pinned → **byte-identical** (`617c554419ac…`);
- `## Questions` empty → exit 2, naming the missing block, nothing written;
- `posting:` names a file that does not exist → exit 3, naming the path;
- a ledger with no `- (NNN)` bullets → exit 2, naming the regeneration;
- one question anchored to a `[[CONFIRM: metric]]` line → brief written with an
  `## Honest gaps` row and a `Do not say` line, exit 5.

The script embedded below is byte-identical to the tested source; the same six
controls were re-run from this file's fenced block.

## Never

- **Never invent an answer, a metric, or a credential.** The ledger is the whole
  universe of what may be said. `[[CONFIRM]]` is spoken as a gap, never as a
  number.
- **Never attribute a phrase to the posting it does not contain.** The `why`
  column is a quotation, and the script checks it.
- **Never research the company into the brief.** If the agent looks something up,
  it says where it came from, in its own reply — the brief carries only the
  posting's words and the ledger's lines, so a stale fact cannot masquerade as
  evidence.
- **Never rehearse pay, start date, or availability.** Those are the client's
  decisions, and a number said out loud in an interview is an offer.
- **Never contact the employer.** No email, no portal, no confirmation call. Folio
  writes; the client sends, calls, and attends.

## Script

Save verbatim; it is standard library only.

```python
#!/usr/bin/env python3
"""Build an interview brief from a ledger + a posting + a question sidecar.

The agent judges which questions the posting implies; this script refuses to
assemble a brief whose citations do not exist. It never invents a fact: an
answer whose evidence line is still a `[[CONFIRM]]` marker becomes an honest
gap, never a rehearsed number.

Exit codes
  0  brief written, every question anchored to a sourced ledger line
  2  structurally unusable input (no ledger bullets, or no questions)
  3  missing or unreadable required field/file
  4  a citation that does not exist (ledger line, or a posting phrase)
  5  brief written, but at least one question has no defensible evidence
"""
from __future__ import annotations

import argparse
import datetime as dt
import re
import sys
from pathlib import Path

REQUIRED = ("employer", "role", "stage", "posting")
ANCHOR = re.compile(r"^- \((\d+)\)\s+(.*)$")
ROLE_HEAD = re.compile(r"^###\s+(.*)$")
MARKER = "[[CONFIRM"


def split_front(text: str) -> tuple[dict[str, str], str]:
    if not text.startswith("---"):
        return {}, text
    parts = text.split("---", 2)
    if len(parts) < 3:
        return {}, text
    meta: dict[str, str] = {}
    for line in parts[1].splitlines():
        if ":" in line:
            key, val = line.split(":", 1)
            meta[key.strip().lower()] = val.strip().strip('"').strip("'")
    return meta, parts[2]


def parse_ledger(text: str) -> tuple[dict[int, str], list[str]]:
    lines: dict[int, str] = {}
    roles: list[str] = []
    for raw in text.splitlines():
        line = raw.strip()
        head = ROLE_HEAD.match(line)
        if head:
            roles.append(head.group(1).strip())
            continue
        m = ANCHOR.match(line)
        if m:
            lines[int(m.group(1))] = m.group(2).strip()
    return lines, roles


def parse_block(body: str, heading: str) -> list[str]:
    out: list[str] = []
    inside = False
    for raw in body.splitlines():
        line = raw.strip()
        if line.startswith("## "):
            inside = line[3:].strip().lower().startswith(heading)
            continue
        if inside and line.startswith("- "):
            out.append(line[2:].strip())
    return out


def parse_questions(body: str) -> list[dict[str, str]]:
    out: list[dict[str, str]] = []
    for chunk in parse_block(body, "questions"):
        fields: dict[str, str] = {}
        for piece in chunk.split("|"):
            if ":" in piece:
                key, val = piece.split(":", 1)
                fields[key.strip().lower()] = val.strip()
            elif piece.strip():
                fields.setdefault("question", piece.strip())
        out.append(fields)
    return out


def norm(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip().lower()


def parse_date(value: str) -> dt.date | None:
    for fmt in ("%Y-%m-%d", "%m/%d/%Y", "%B %d, %Y", "%b %d, %Y"):
        try:
            return dt.datetime.strptime(value.strip(), fmt).date()
        except ValueError:
            continue
    return None


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("prep")
    ap.add_argument("--ledger", required=True)
    ap.add_argument("--out", default=".")
    ap.add_argument("--today", default=None)
    args = ap.parse_args(argv)

    prep_path = Path(args.prep)
    text = prep_path.read_text(encoding="utf-8")
    meta, body = split_front(text)

    missing = [f for f in REQUIRED if not meta.get(f)]
    if missing:
        print(f"REFUSED: prep is missing {', '.join(missing)} — an interview brief is for one "
              f"named interview, not a genre", file=sys.stderr)
        return 3

    posting_path = Path(meta["posting"])
    if not posting_path.is_absolute():
        posting_path = prep_path.parent / posting_path
    if not posting_path.is_file():
        print(f"REFUSED: posting {posting_path} does not exist — paste it verbatim first, "
              f"never summarise a job from memory", file=sys.stderr)
        return 3
    posting = posting_path.read_text(encoding="utf-8")
    if len(norm(posting)) < 40:
        print(f"REFUSED: posting {posting_path} is empty or a stub — the brief's `why` column "
              f"quotes the posting, so there is nothing to quote", file=sys.stderr)
        return 3

    ledger_path = Path(args.ledger)
    if not ledger_path.is_file():
        print(f"REFUSED: ledger {ledger_path} does not exist — run `resume.py ledger` first",
              file=sys.stderr)
        return 3
    anchors, roles = parse_ledger(ledger_path.read_text(encoding="utf-8"))
    if not anchors:
        print("REFUSED: the ledger has no `- (line) text` bullets — regenerate it with "
              "`resume.py ledger`, an unanchored brief cannot be checked", file=sys.stderr)
        return 2

    questions = parse_questions(body)
    if not questions:
        print("REFUSED: no `## Questions` bullets — the brief exists to map the questions the "
              "posting implies onto evidence, and none were named", file=sys.stderr)
        return 2

    rows: list[dict[str, object]] = []
    for i, q in enumerate(questions, 1):
        label = q.get("question", "").strip().strip('"').strip("\u201c\u201d")
        if not label:
            print(f"REFUSED: question {i} has no text before the first `|`", file=sys.stderr)
            return 2
        why = q.get("why", "").strip().strip('"')
        if not why:
            print(f"REFUSED: question {i} has no `why:` — the posting phrase that makes this "
                  f"question likely is the only licence to rehearse it", file=sys.stderr)
            return 4
        if norm(why) not in norm(posting):
            print(f"REFUSED: question {i} cites {why!r}, which is not in the posting — a `why` "
                  f"the employer never wrote is a question invented, not implied", file=sys.stderr)
            return 4
        raw_anchor = re.sub(r"[^0-9]", "", q.get("anchor", ""))
        if not raw_anchor:
            print(f"REFUSED: question {i} has no `anchor:` ledger line", file=sys.stderr)
            return 4
        anchor = int(raw_anchor)
        if anchor not in anchors:
            print(f"REFUSED: question {i} anchors ledger line {anchor}, which does not exist — "
                  f"a citation to a line the ledger lacks is a fabricated credential",
                  file=sys.stderr)
            return 4
        evidence = anchors[anchor]
        gap = q.get("gap", "").strip().lower() in {"yes", "true", "1"}
        unconfirmed = MARKER in evidence or gap
        rows.append({"n": i, "q": label, "why": why, "anchor": anchor, "evidence": evidence,
                     "status": "honest gap" if unconfirmed else "defensible",
                     "unconfirmed": unconfirmed})

    today = parse_date(args.today) if args.today else dt.date.today()
    interview = parse_date(meta.get("interview_date", "")) if meta.get("interview_date") else None
    gaps = [r for r in rows if r["unconfirmed"]]
    asks = parse_block(body, "ask them")

    lines: list[str] = []
    lines.append(f"# Interview brief — {meta['role']} at {meta['employer']}")
    lines.append("")
    lines.append(f"- Stage: {meta['stage']}")
    if meta.get("format"):
        lines.append(f"- Format: {meta['format']}")
    if interview:
        lines.append(f"- Interview: {interview.isoformat()}")
    lines.append(f"- Prepared: {today.isoformat() if today else 'unknown'}")
    lines.append(f"- Evidence base: {ledger_path.name} — {len(roles)} role(s), "
                 f"{len(anchors)} anchored line(s); posting {posting_path.name}")
    lines.append("")
    lines.append("## Question → evidence")
    lines.append("")
    lines.append("| # | Likely question | The posting's words | Ledger line | Status |")
    lines.append("|---|---|---|---|---|")
    for i, r in enumerate(rows, 1):
        lines.append(f"| {r['n']} | {r['q']} | \"{r['why']}\" | {r['anchor']}: {r['evidence'][:110]} | {r['status']} |")
    lines.append("")
    lines.append("## Honest gaps")
    lines.append("")
    if gaps:
        for r in gaps:
            lines.append(f"- Q{r['n']} \"{r['q']}\" — ledger line {r['anchor']} is not "
                         f"defensible as it stands. Answer with the closest true number, or say "
                         f"plainly that the figure is not in hand. Never estimate live.")
        lines.append("- Close the gap in the ledger first if the number exists anywhere the client "
                     "supplied; until then it is a spoken answer, not a bullet.")
    else:
        lines.append("- None: every question maps to a sourced ledger line. The remaining risk is "
                     "delivery, not evidence.")
    lines.append("")
    lines.append("## Do not say")
    lines.append("")
    if gaps:
        for r in gaps:
            lines.append(f"- No number for \"{r['q']}\" beyond ledger line {r['anchor']}.")
    lines.append("- No certification, license, or system the ledger does not name.")
    lines.append("- No employer, title, or date that differs from the ledger's own.")
    lines.append("- No promise about pay, start date, or availability the client has not set.")
    lines.append("")
    lines.append("## Ask them")
    lines.append("")
    if asks:
        lines.extend(f"- {a}" for a in asks)
    else:
        lines.append("- (none written) Add 2–3 questions for the interviewer before the call; an "
                     "interview with no questions reads as no interest.")
    lines.append("")
    lines.append("## Rehearse")
    lines.append("")
    for r in rows:
        if r["unconfirmed"]:
            lines.append(f"- [ ] Q{r['n']}: say the gap out loud once, in one sentence, "
                         f"then one line of what transfers from ledger line {r['anchor']}.")
        else:
            lines.append(f"- [ ] Q{r['n']}: STAR from ledger line {r['anchor']} — "
                         f"number first, then the outcome.")
    lines.append("- [ ] Read every number cited above aloud once; the number the client cannot say "
                 "is the number that loses the offer.")
    lines.append("- [ ] Confirm the time, format, and address in writing 24 hours ahead.")
    lines.append("- [ ] Operator sends, calls, and attends. Folio writes; it never contacts an employer.")

    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    brief = out_dir / "interview-brief.md"
    brief.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote {brief} — {len(rows)} question(s), {len(gaps)} honest gap(s), "
          f"{len(asks)} question(s) for the interviewer")
    return 5 if gaps else 0


if __name__ == "__main__":
    raise SystemExit(main())
```
