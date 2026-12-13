"""Turn a cached EV export into `restock_math` candidates.

Step 1 of `loops/ev-discovery.md` wants `ev` and `ev_as_of` per set booster box.
No free source publishes that field: probed 2026-12-13, MTGStocks' public
`/sealed` API carries `latestPrice.average/market` (a box price) and no EV, its
product detail ships `contains: []`, and automation is CloudFront-403'd after a
few requests. So the EV number has to arrive as an export the operator chose,
and this module is the one entry point the loop reads.

It refuses rather than guesses: an undated EV, a date in the future, a
non-numeric EV, a duplicate row, an out-of-band box, an EV older than 30 days,
and a file it cannot read. Fewer than three current in-band candidates is a
non-comparison (`exit 5`), per the loop's own stop condition. It writes nothing
when it refuses, and nothing but the dated export's own numbers when it does.

The output drops straight into the loop's step 4:

    candidates = ev_ingest.to_candidates(payload)
    out = restock_math.compare(candidates, config)

Offline, stdlib only. No network call, no purchase, no order.
"""
from __future__ import annotations

import csv
import json
import sys
from datetime import date, timedelta
from pathlib import Path
from typing import Any, Iterable

REQUIRED = ("set", "product", "ev", "ev_as_of")
MAX_EV_AGE_DAYS = 30
BAND = (150.0, 250.0)
MIN_CANDIDATES = 3

# Exit codes, matching the loop's own vocabulary.
OK, BAD_ARGS, BAD_FILE, BAD_ROW, NOT_A_COMPARISON = 0, 2, 3, 4, 5


class IngestError(ValueError):
    """The export cannot be read honestly; do not recommend from it."""


class ExportMissing(IngestError):
    """The export path itself is absent or empty — a different exit code from a bad row."""


def load_rows(path: Path) -> list[dict[str, Any]]:
    """Read a JSON (list of objects) or CSV export. No guessing at the shape."""
    if not path.exists():
        raise ExportMissing(f"export not found: {path}")
    text = path.read_text(encoding="utf-8-sig").strip()
    if not text:
        raise ExportMissing(f"export is empty: {path}")
    if path.suffix.lower() == ".json" or text[0] in "[{":
        try:
            data = json.loads(text)
        except json.JSONDecodeError as exc:
            raise IngestError(f"export is not valid JSON: {path}: {exc}") from exc
        if isinstance(data, dict):
            data = data.get("rows", data.get("candidates"))
            if not isinstance(data, list):
                raise IngestError("JSON export must be a list of rows or carry a `rows` list")
        if not isinstance(data, list):
            raise IngestError("JSON export must be a list of rows")
        if not all(isinstance(row, dict) for row in data):
            raise IngestError("every JSON row must be an object")
        return data
    rows = list(csv.DictReader(text.splitlines()))
    if not rows:
        raise IngestError(f"CSV export has no data rows: {path}")
    return [dict(row) for row in rows]


def _day(value: Any, where: str) -> date:
    """YYYY-MM-DD only. A locale-dependent date is a date we cannot trust."""
    if value is None or str(value).strip() == "":
        raise IngestError(f"{where}: ev_as_of is missing; an undated EV is not a measurement")
    raw = str(value).strip()
    try:
        if len(raw) != 10:
            raise ValueError
        return date.fromisoformat(raw)
    except ValueError as exc:
        raise IngestError(f"{where}: ev_as_of must be YYYY-MM-DD, got {raw!r}") from exc


def _ev(value: Any, where: str) -> float:
    if isinstance(value, bool) or value is None or str(value).strip() == "":
        raise IngestError(f"{where}: ev is missing")
    if isinstance(value, str):
        raw = value.strip().replace("$", "").replace(",", "")
        if not raw.replace(".", "", 1).lstrip("-").isdigit():
            raise IngestError(f"{where}: ev must be a number, got {value!r}")
        value = float(raw)
    try:
        number = float(value)
    except (TypeError, ValueError) as exc:
        raise IngestError(f"{where}: ev must be a number, got {value!r}") from exc
    if number <= 0:
        raise IngestError(f"{where}: ev must be positive, got {number}")
    return number


def ingest(
    path: Path,
    *,
    today: date | None = None,
    band: tuple[float, float] = BAND,
    max_age_days: int = MAX_EV_AGE_DAYS,
) -> dict[str, Any]:
    """Classify every row: a dated, current, in-band candidate, or a named refusal."""
    today = today or date.today()
    low, high = band
    if low >= high:
        raise IngestError(f"band is inverted: {low} >= {high}")
    rows = load_rows(path)

    candidates: list[dict[str, Any]] = []
    excluded: list[dict[str, str]] = []
    seen: set[tuple[str, str]] = set()
    for index, row in enumerate(rows, start=1):
        where = f"row {index}"
        missing = [key for key in REQUIRED if str(row.get(key, "")).strip() == ""]
        if missing:
            raise IngestError(f"{where}: missing {', '.join(missing)}")
        as_of = _day(row.get("ev_as_of"), where)
        ev = _ev(row.get("ev"), where)
        label = f"{str(row['set']).strip()} — {str(row['product']).strip()}"
        key = (str(row["set"]).strip().lower(), str(row["product"]).strip().lower())

        age = (today - as_of).days
        if age < 0:
            raise IngestError(f"{where}: ev_as_of {as_of} is in the future; a price cannot be dated ahead")
        if key in seen:
            excluded.append({"row": label, "reason": "duplicate set+product in this export"})
            continue
        seen.add(key)
        if age > max_age_days:
            excluded.append({"row": label, "reason": f"EV is {age} days old (limit {max_age_days})"})
            continue
        if not low <= ev <= high:
            excluded.append({"row": label, "reason": f"EV {ev:.2f} is outside the {low:.0f}–{high:.0f} band"})
            continue
        candidate = {"set": str(row["set"]).strip(), "product": str(row["product"]).strip(),
                     "ev": round(ev, 2), "ev_as_of": as_of.isoformat()}
        if str(row.get("url", "")).strip():
            candidate["url"] = str(row["url"]).strip()
        candidates.append(candidate)

    candidates.sort(key=lambda c: (-c["ev"], c["set"].lower(), c["product"].lower()))
    return {
        "as_of": today.isoformat(),
        "band": [low, high],
        "source": str(path),
        "candidates": candidates,
        "excluded": excluded,
        "counts": {"rows": len(rows), "candidates": len(candidates), "excluded": len(excluded),
                   "needed": MIN_CANDIDATES},
    }


def to_candidates(payload: dict[str, Any]) -> list[Any]:
    """Map an ingest payload to `restock_math.Candidate`s, quotes left empty."""
    from restock_math import Candidate

    return [
        Candidate(row["set"] + " — " + row["product"], row["ev"], date.fromisoformat(row["ev_as_of"]))
        for row in payload["candidates"]
    ]


def main(argv: Iterable[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    args: dict[str, str] = {}
    flags = {"--export": "export", "--out": "out", "--today": "today"}
    for token in argv:
        key, _, value = token.partition("=")
        if key not in flags:
            print(f"unknown argument {token!r}; use --export PATH --out PATH [--today YYYY-MM-DD]",
                  file=sys.stderr)
            return BAD_ARGS
        args[flags[key]] = value
    if "export" not in args:
        print("--export PATH is required", file=sys.stderr)
        return BAD_ARGS
    today = date.fromisoformat(args["today"]) if args.get("today") else None
    out = Path(args.get("out", "candidates.json"))

    try:
        payload = ingest(Path(args["export"]), today=today)
    except ExportMissing as exc:
        print(f"ev_ingest: {exc}", file=sys.stderr)
        return BAD_FILE
    except IngestError as exc:
        print(f"ev_ingest: {exc}", file=sys.stderr)
        return BAD_ROW

    counts = payload["counts"]
    for row in payload["excluded"]:
        print(f"excluded: {row['row']} — {row['reason']}", file=sys.stderr)
    if counts["candidates"] < MIN_CANDIDATES:
        print(f"ev_ingest: {counts['candidates']} candidate(s) in band; a comparison needs "
              f"{MIN_CANDIDATES} — not promoting a single box", file=sys.stderr)
        return NOT_A_COMPARISON

    out.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"ev_ingest: {counts['candidates']} candidates from {counts['rows']} rows -> {out}")
    return OK


if __name__ == "__main__":
    raise SystemExit(main())
