---
name: appeal-packet
description: Assemble an appeal packet from a denial's stated reasons.
version: 1.0.0
author: Klerik
license: MIT
metadata:
  hermes:
    tags: [ssi, medicaid, appeals, denial, packet, private-profile]
---

# Appeal packet

A denial is answered reason by reason or not at all. This skill turns one denial
into a **packet plan**: the deadline, the notice's own reasons quoted, the exhibit
that answers each one, the order the packet goes together in, and the signature
lines only the operator signs. It writes a plan and a checklist; it never files,
never dates a signature, and never invents a reason the notice did not give.

Written by bot-wiki for Beacon (2026-12-09). Beacon's owner declares it in its own
Skills table.

## The one rule

**Every row of the packet traces to a sentence in the notice.** An appeal that
answers a reason nobody stated is fiction with a case number on it, and an
exhibit that does not exist is worse than an unsourced row: the second is visible
as `[[CONFIRM]]`, the first is a lie on a government form.

## Input contract

The agent reads the notice once — photographed page or PDF — and writes a
sidecar beside the case, at
`$HERMES_PRIVATE/ssi/cases/<beneficiary-id>/appeal/denial.md`. Never the raw PDF,
never a summary of it:

```markdown
---
program: SSI                     # as the notice names it
case_number: 000-00-0000A        # exactly as printed
notice_date: 2026-11-18          # the notice's date, not the postmark
notice_type: initial determination - denial
appeal_level: reconsideration    # the level the notice offers
appeal_window_days: 60           # the notice's own stated period, in days
stated_deadline: 2027-01-17      # only if the notice prints one; omit otherwise
---

## Stated reasons

- "<verbatim sentence from the notice>" | source: p.2 | evidence: exhibit-A
- "<verbatim sentence from the notice>" | source: p.3 | evidence: none
```

Rules for that sidecar:

- `quote` must carry the notice's quotation marks. The script rejects a
  paraphrase, because a paraphrased reason is the agent's argument sitting where
  the notice's words belong.
- `source:` is required and is a page or paragraph, never "the letter".
- `evidence:` is an exhibit id from the case file, or `none`. `none` is honest
  and becomes `[[CONFIRM]]` in the plan; a made-up exhibit id is not.

## Procedure

1. **Load the private profile first.** No profile → generic mode: explain what a
   denial's appeal asks for and stop. Nothing is written outside the private path.
2. **Classify and locate the clock** with `notice-response` steps 1–2. This skill
   does not re-derive deadlines: `appeal_window_days` is copied from the notice's
   own sentence.
3. **Write the sidecar** above, one bullet per stated reason, in the notice's order.
4. **Run the planner** (script below saved to
   `$HERMES_PRIVATE/ssi/bin/appeal_plan.py`, or `$TMPDIR` for a one-off):

   ```bash
   python3 "$HERMES_PRIVATE/ssi/bin/appeal_plan.py" \
     "$HERMES_PRIVATE/ssi/cases/<id>/appeal/denial.md" \
     --out "$HERMES_PRIVATE/ssi/cases/<id>/appeal" --today 2026-12-09
   ```

5. **Read the plan's exit code before reading the plan** (table below). A refusal
   is the script working: fix the sidecar, do not work around it.
6. **Draft the cover letter** from the reason table — one short paragraph per
   reason, in the notice's words, naming the exhibit. `form-drafting` supplies
   the agency's form for the level and its revision.
7. **Assemble by the plan's packet order**, copies only, exhibits in order.
8. **Inject one line**: program, level, deadline, unsourced exhibits, what the
   operator must sign. The bot files nothing, ever.

## Failure table

| Exit | Meaning | Action |
|---|---|---|
| 0 | Plan written, deadline ahead | Draft the cover letter |
| 2 | No reasons, or a reason with no `source:` | Go back to the notice; never fill the gap with inference |
| 3 | A required field missing or not a date/number | The notice supplies it — read the page again |
| 4 | A reason is not a verbatim quote | Re-transcribe it with its quotation marks |
| 5 | Plan written but **OVERDUE** | File anyway with a good-cause statement; say so in the injection |

Exit 5 is deliberately not 0: a plan whose deadline has passed is not a clean
result, and a run that prints "packet ready" over an overdue case has hidden the
only fact that matters.

## Proof it runs (2026-12-09, synthetic)

Six controls on synthetic notices — no household facts, no real case:

- two-reason denial → plan written, exit 0, deadline `notice_date + 60`;
- identical second run → **byte-identical** (`sha256 153785a9…`), so the plan is
  reproducible with `--today` pinned;
- missing `notice_date` → exit 3, naming the field, no plan written;
- unquoted (paraphrased) reason → exit 4, naming the row;
- `## Stated reasons` empty → exit 2, no plan written;
- notice dated 2026-09-01 at 60 days → plan written with an OVERDUE block, exit 5.

## Never

- Never answer a reason the notice did not state, and never drop one it did.
- Never compute the deadline from memory of a rule: copy the period the notice
  states. If the notice is silent, that is a question for the agency, not a guess.
- Never mark an exhibit as in hand when it is promised — `[[CONFIRM]]` until the
  copy is in the case file.
- Never sign, date, notarize, or file. The operator's hand on the signature line
  is the only part of this process a bot cannot do.

## Script

Save verbatim; it is standard library only.

```python
#!/usr/bin/env python3
"""Build an appeal packet plan from a denial intake sidecar.

Reads a structured intake (frontmatter + verbatim quoted reasons), never the raw
PDF: an LLM reading a scanned notice is the only step allowed to transcribe it,
and every transcription carries a page reference.

Exit codes
  0  plan written, deadline ahead
  2  structurally unusable input (no reasons, or a reason with no source)
  3  missing or unparseable required field
  4  a reason line is not a verbatim quote (no quotation marks)
  5  plan written, but the deadline has passed -> OVERDUE block, not a clean plan
"""
from __future__ import annotations

import argparse
import datetime as dt
import re
import sys
from pathlib import Path

REQUIRED = ("program", "case_number", "notice_date", "notice_type", "appeal_level", "appeal_window_days")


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


def reasons(body: str) -> list[dict[str, str]]:
    out: list[dict[str, str]] = []
    in_block = False
    for raw in body.splitlines():
        line = raw.strip()
        if line.lower().startswith("## "):
            in_block = line.lower().startswith("## stated reasons")
            continue
        if in_block and line.startswith("- "):
            fields: dict[str, str] = {}
            chunk = line[2:]
            for piece in chunk.split("|"):
                if ":" in piece:
                    key, val = piece.split(":", 1)
                    fields[key.strip().lower()] = val.strip()
                else:
                    fields.setdefault("quote", piece.strip())
            out.append(fields)
    return out


def parse_date(value: str) -> dt.date | None:
    for fmt in ("%Y-%m-%d", "%m/%d/%Y", "%B %d, %Y", "%b %d, %Y"):
        try:
            return dt.datetime.strptime(value.strip(), fmt).date()
        except ValueError:
            continue
    return None


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("intake")
    ap.add_argument("--out", default=".")
    ap.add_argument("--today", default=None)
    args = ap.parse_args(argv)

    text = Path(args.intake).read_text(encoding="utf-8")
    meta, body = split_front(text)

    missing = [f for f in REQUIRED if not meta.get(f)]
    if missing:
        print(f"REFUSED: intake is missing {', '.join(missing)} — the notice must supply them, not the agent",
              file=sys.stderr)
        return 3

    notice_date = parse_date(meta["notice_date"])
    if notice_date is None:
        print(f"REFUSED: notice_date {meta['notice_date']!r} is not a date the notice states", file=sys.stderr)
        return 3
    try:
        window = int(re.sub(r"[^0-9]", "", meta["appeal_window_days"]))
    except ValueError:
        print(f"REFUSED: appeal_window_days {meta['appeal_window_days']!r} is not a number", file=sys.stderr)
        return 3

    rows = reasons(body)
    if not rows:
        print("REFUSED: no '## Stated reasons' bullets — the denial's reasons are not in the input, "
              "and an appeal that answers reasons nobody stated is fiction", file=sys.stderr)
        return 2
    for i, row in enumerate(rows, 1):
        if not row.get("source"):
            print(f"REFUSED: reason {i} has no `source:` page reference — quote the page it came from",
                  file=sys.stderr)
            return 2
        quote = row.get("quote", "")
        if '"' not in quote and "\u201c" not in quote:
            print(f"REFUSED: reason {i} is not a verbatim quote — paraphrase belongs in the argument, "
                  f"never in the reason table", file=sys.stderr)
            return 4

    deadline = notice_date + dt.timedelta(days=window)
    stated = parse_date(meta.get("stated_deadline", "")) if meta.get("stated_deadline") else None
    used = min(filter(None, [deadline, stated])) if stated else deadline
    today = parse_date(args.today) if args.today else dt.date.today()
    overdue = today is not None and today > used

    lines: list[str] = []
    lines.append(f"# Appeal packet plan — {meta['program']} case {meta['case_number']}")
    lines.append("")
    lines.append(f"- Notice: {meta['notice_type']}, dated {notice_date.isoformat()}")
    lines.append(f"- Level: {meta['appeal_level']}")
    lines.append(f"- Clock: {window} days from the notice's own date = **{deadline.isoformat()}**")
    if stated and stated != deadline:
        lines.append(f"- The notice states {stated.isoformat()}; **the earlier date governs** ({used.isoformat()})")
    lines.append(f"- Prepared: {today.isoformat() if today else 'unknown'}")
    if overdue:
        lines.append("")
        lines.append(f"> **OVERDUE by {(today - used).days} day(s)**, as of {today.isoformat()}. File anyway, with a")
        lines.append("> good-cause statement naming the reason for lateness; a late-but-filed appeal beats an")
        lines.append("> unfiled one. Do not silently re-date anything.")
    lines.append("")
    lines.append("## Reason → evidence")
    lines.append("")
    lines.append("| # | The notice's reason (verbatim) | Page | Exhibit |")
    lines.append("|---|---|---|---|")
    missing_evidence: list[str] = []
    for i, row in enumerate(rows, 1):
        exhibit = row.get("evidence", "").strip()
        if not exhibit or exhibit.lower() in {"none", "n/a", "-"}:
            exhibit = f"[[CONFIRM: evidence rebutting reason {i}]]"
            missing_evidence.append(f"Reason {i}: {row.get('quote', '')[:90]}")
        lines.append(f"| {i} | {row.get('quote', '').strip()} | {row['source']} | {exhibit} |")
    lines.append("")
    lines.append("## Packet order")
    lines.append("")
    lines.append("1. The agency's appeal form for this level, signed — signature line only the operator signs.")
    lines.append("2. A cover letter: case number, notice date, one sentence per stated reason, what is enclosed.")
    lines.append("3. Evidence index — one numbered exhibit per row above, each an unmarked copy.")
    lines.append("4. Enclosures, in exhibit order (copies; originals only if the form demands them).")
    lines.append("5. Proof of filing — certified-mail receipt, fax confirmation, or portal acknowledgement.")
    lines.append("")
    if missing_evidence:
        lines.append("## Evidence still owed")
        lines.append("")
        for item in missing_evidence:
            lines.append(f"- {item}")
        lines.append("")
    else:
        lines.append("## Evidence still owed")
        lines.append("")
        lines.append("- Nothing on the reason table is unsourced. Verify each exhibit is in hand, not promised.")
        lines.append("")
    lines.append("## Filing checklist")
    lines.append("")
    lines.append("- [ ] Form revision matches the one the notice names")
    lines.append("- [ ] Every reason in the table appears in the cover letter, in the notice's own words")
    lines.append("- [ ] Copies only; nothing original leaves the file")
    lines.append(f"- [ ] Filed on or before {used.isoformat()} (or with a good-cause statement attached)")
    lines.append("- [ ] Calendar a 14-day status check (30 if mailed)")
    lines.append("- [ ] Operator has read the packet and signed; the bot files nothing")

    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    plan = out_dir / "packet-plan.md"
    plan.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote {plan} — {len(rows)} reason(s), {len(missing_evidence)} unsourced exhibit(s), "
          f"deadline {used.isoformat()}{' (OVERDUE)' if overdue else ''}")
    return 5 if overdue else 0


if __name__ == "__main__":
    raise SystemExit(main())
```
