#!/usr/bin/env python3
"""Validate a Nous Racers item table before Unity exists to author it.

The game's runtime contract is `ItemBox.Take(): ItemDefinition`; this script
validates the same contract as JSON so items can be written, reviewed and
gate-checked without an editor. It refuses rather than warns: an item with no
counterplay is undodgeable, and an undodgeable item is not a design choice.

Exit codes
    0  table valid
    2  usage (wrong arguments)
    3  file missing or unreadable
    4  contract violation (shape, vocabulary, roll table, duplicate id)
    5  coverage (fewer than three items, or a missing archetype)
    6  banned name (Nintendo asset, character or music reference)
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

SCHEMA = "nrcu-items/v1"
ARCHETYPES = ("boost", "projectile", "trap")
TARGETING = ("self", "forward", "nearest-ahead", "nearest-behind", "all")
TRAVEL = ("instant", "projectile", "ground", "homing")
HIT_RESPONSE = ("none", "slow", "spin", "stall", "boost-denied")

# A counterplay a *target* can perform. If none of these answers an item, it is
# undodgeable whatever else the table claims.
DODGE = ("swerve", "hop", "brake", "block", "drop-behind")
STATIC = ("hold-the-line", "stay-inside", "take-the-outside")
COUNTERPLAY = DODGE + STATIC

# Hold point: no Nintendo assets, names or music. Matching is on whole tokens so
# "startline" does not trip "star".
BANNED = (
    "mushroom", "shell", "banana", "star", "feather", "thunder", "blooper",
    "boo", "bobomb", "chomp", "bulletbill", "superclover", "fireflower",
)

FIELD_ORDER = ("id", "archetype", "targeting", "travel", "hit_response",
               "duration_s", "cooldown_s", "counterplay", "roll")
RACERS = 8


def tokens(text: str) -> set[str]:
    return set(re.findall(r"[a-z0-9]+", str(text).lower()))


def check_item(item: dict, seen: set[str]) -> list[str]:
    problems: list[str] = []
    where = item.get("id") or "<no id>"

    missing = [k for k in FIELD_ORDER if k not in item]
    if missing:
        return [f"{where}: missing {', '.join(missing)}"]

    if not isinstance(item["id"], str) or not item["id"]:
        problems.append(f"{where}: id must be a non-empty string")
    elif item["id"] in seen:
        problems.append(f"{where}: duplicate id")
    else:
        seen.add(item["id"])

    if item["archetype"] not in ARCHETYPES:
        problems.append(f"{where}: archetype {item['archetype']!r} not in {ARCHETYPES}")
    if item["targeting"] not in TARGETING:
        problems.append(f"{where}: targeting {item['targeting']!r} not in {TARGETING}")
    if item["travel"] not in TRAVEL:
        problems.append(f"{where}: travel {item['travel']!r} not in {TRAVEL}")
    if item["hit_response"] not in HIT_RESPONSE:
        problems.append(f"{where}: hit_response {item['hit_response']!r} not in {HIT_RESPONSE}")

    for field in ("duration_s", "cooldown_s"):
        value = item[field]
        if not isinstance(value, (int, float)) or isinstance(value, bool) or value < 0:
            problems.append(f"{where}: {field} must be a number >= 0")

    # An instant self-buff may legitimately have no cooldown; anything that
    # touches another kart must not be spammable.
    if (item["targeting"] != "self" or item["hit_response"] != "none") and item.get("cooldown_s") == 0:
        problems.append(f"{where}: a non-self item needs cooldown_s > 0")

    counter = item["counterplay"]
    affects_others = item["targeting"] != "self" or item["hit_response"] != "none"
    if not isinstance(counter, list) or not counter:
        if affects_others:
            problems.append(f"{where}: undodgeable - counterplay is empty")
        else:
            problems.append(f"{where}: counterplay is empty")
    else:
        unknown = [c for c in counter if c not in COUNTERPLAY]
        if unknown:
            problems.append(f"{where}: unknown counterplay {unknown}")
        if affects_others and not any(c in DODGE for c in counter):
            problems.append(
                f"{where}: undodgeable - no dodge a target can perform "
                f"(needs one of {DODGE})"
            )
    if item["travel"] == "homing" and isinstance(counter, list):
        if not any(c in ("swerve", "hop", "block") for c in counter):
            problems.append(f"{where}: homing item with no swerve/hop/block answer")

    roll = item["roll"]
    if not isinstance(roll, dict):
        problems.append(f"{where}: roll must be an object")
    else:
        for key in ("min_position", "max_position", "weight"):
            if key not in roll:
                problems.append(f"{where}: roll missing {key}")
        if all(k in roll for k in ("min_position", "max_position", "weight")):
            lo, hi, w = roll["min_position"], roll["max_position"], roll["weight"]
            for name, v in (("min_position", lo), ("max_position", hi)):
                if not isinstance(v, int) or isinstance(v, bool) or not 1 <= v <= RACERS:
                    problems.append(f"{where}: roll {name} must be an int in 1..{RACERS}")
            if isinstance(lo, int) and isinstance(hi, int) and lo > hi:
                problems.append(f"{where}: roll min_position {lo} > max_position {hi}")
            if not isinstance(w, (int, float)) or isinstance(w, bool) or w <= 0:
                problems.append(f"{where}: roll weight must be > 0")

    for word in tokens(item.get("id", "")) | tokens(item.get("label", "")):
        if word in BANNED:
            problems.append(f"{where}: banned name {word!r} - no Nintendo assets or names")
    return problems


def classify(problems: list[str]) -> int:
    if any("banned name" in p for p in problems):
        return 6
    if all(p.startswith("coverage:") for p in problems):
        return 5
    return 4


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("usage: item_check.py <items.json>", file=sys.stderr)
        return 2
    path = Path(argv[1])
    if not path.exists():
        print(f"FINDING: {path} does not exist - nothing was checked", file=sys.stderr)
        return 3
    try:
        data = json.loads(path.read_text())
    except (OSError, json.JSONDecodeError) as exc:
        print(f"FINDING: {path} is not readable JSON ({exc})", file=sys.stderr)
        return 4

    problems: list[str] = []
    if data.get("schema") != SCHEMA:
        problems.append(f"schema {data.get('schema')!r} != {SCHEMA!r}")
    items = data.get("items")
    if not isinstance(items, list) or not items:
        print("FINDING: table has no items - nothing was checked", file=sys.stderr)
        return 4

    seen: set[str] = set()
    for item in items:
        if not isinstance(item, dict):
            problems.append("item is not an object")
            continue
        problems.extend(check_item(item, seen))

    # Coverage is checked after shape, so a three-item table with one broken item
    # reports the break rather than a phantom coverage gap.
    if not problems:
        found = {i["archetype"] for i in items}
        if len(items) < 3:
            problems.append(f"coverage: {len(items)} items, needs at least 3")
        missing = [a for a in ARCHETYPES if a not in found]
        if missing:
            problems.append(f"coverage: no item for archetype {', '.join(missing)}")
        if not any(i["roll"]["min_position"] == 1 for i in items):
            problems.append("roll: no item is legal at position 1 - the leader can never draw")

    if problems:
        for p in problems:
            print(f"FAIL {p}")
        return classify(problems)

    canonical = json.dumps(
        [{k: i[k] for k in FIELD_ORDER} for i in sorted(items, key=lambda x: x["id"])],
        sort_keys=True,
    )
    counts = {a: sum(1 for i in items if i["archetype"] == a) for a in ARCHETYPES}
    print(f"OK items={len(items)} " + " ".join(f"{a}={n}" for a, n in counts.items()))
    print(f"table_sha256={hashlib.sha256(canonical.encode()).hexdigest()}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
