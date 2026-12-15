"""Item-table contract gate: refuses undodgeable items and Nintendo names.

Synthetic fixtures only; no NRCU lore and no real item table is asserted here.
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest

SKILL = Path(__file__).parents[1] / "skills" / "item-system"
CHECK = SKILL / "scripts" / "item_check.py"
EXAMPLE = SKILL / "examples" / "items.example.json"


def base_item(**over):
    item = {
        "id": "lane",
        "label": "Lane",
        "archetype": "projectile",
        "targeting": "forward",
        "travel": "projectile",
        "hit_response": "spin",
        "duration_s": 1.0,
        "cooldown_s": 5,
        "counterplay": ["swerve"],
        "roll": {"min_position": 1, "max_position": 8, "weight": 1},
    }
    item.update(over)
    return item


def table(*items):
    return {"schema": "nrcu-items/v1", "items": list(items)}


def three(**over_last):
    last = dict(id="c", archetype="trap", travel="ground", hit_response="slow")
    last.update(over_last)
    return table(
        base_item(id="a"),
        base_item(id="b", archetype="boost", targeting="self", hit_response="none", cooldown_s=0),
        base_item(**last),
    )


def run(tmp_path, payload, name="items.json"):
    path = tmp_path / name
    if isinstance(payload, str):
        path.write_text(payload)
    else:
        path.write_text(json.dumps(payload))
    proc = subprocess.run([sys.executable, str(CHECK), str(path)],
                          capture_output=True, text=True)
    return proc.returncode, proc.stdout + proc.stderr


def test_example_table_is_valid(tmp_path):
    code, out = run(tmp_path, json.loads(EXAMPLE.read_text()))
    assert code == 0, out
    assert "OK items=4" in out
    assert "boost=1" in out and "projectile=2" in out and "trap=1" in out


def test_example_repeats_byte_identically(tmp_path):
    first = run(tmp_path, json.loads(EXAMPLE.read_text()))
    second = run(tmp_path, json.loads(EXAMPLE.read_text()))
    assert first[0] == 0 and second[0] == 0
    assert first[1] == second[1]
    assert "table_sha256=" in first[1]


def test_missing_file_exits_3(tmp_path):
    proc = subprocess.run([sys.executable, str(CHECK), str(tmp_path / "absent.json")],
                          capture_output=True, text=True)
    assert proc.returncode == 3
    assert "nothing was checked" in proc.stdout + proc.stderr


def test_unreadable_json_exits_4(tmp_path):
    code, out = run(tmp_path, "{not json")
    assert code == 4
    assert "not readable JSON" in out


def test_empty_table_exits_4(tmp_path):
    code, out = run(tmp_path, table())
    assert code == 4
    assert "no items" in out


def test_empty_counterplay_is_undodgeable(tmp_path):
    code, out = run(tmp_path, three(counterplay=[]))
    assert code == 4
    assert "undodgeable" in out


def test_static_advice_is_not_counterplay(tmp_path):
    code, out = run(tmp_path, three(counterplay=["hold-the-line"]))
    assert code == 4
    assert "undodgeable" in out


def test_homing_needs_a_dodge(tmp_path):
    code, out = run(tmp_path, three(travel="homing", counterplay=["brake"]))
    assert code == 4
    assert "homing" in out


def test_banned_nintendo_name_exits_6(tmp_path):
    code, out = run(tmp_path, three(id="blue-shell", label="Blue Shell"))
    assert code == 6
    assert "banned name" in out


def test_under_three_items_exits_5(tmp_path):
    code, out = run(tmp_path, table(base_item(id="a")))
    assert code == 5
    assert "needs at least 3" in out


def test_missing_archetype_exits_5(tmp_path):
    payload = table(base_item(id="a"), base_item(id="b"), base_item(id="c"))
    code, out = run(tmp_path, payload)
    assert code == 5
    assert "boost" in out and "trap" in out


def test_duplicate_id_exits_4(tmp_path):
    payload = table(base_item(id="a"), base_item(id="a"),
                    base_item(id="c", archetype="trap", travel="ground", hit_response="slow"),
                    base_item(id="d", archetype="boost", targeting="self", hit_response="none", cooldown_s=0))
    code, out = run(tmp_path, payload)
    assert code == 4
    assert "duplicate id" in out


def test_leader_must_be_able_to_draw(tmp_path):
    payload = table(
        base_item(id="a", roll={"min_position": 2, "max_position": 8, "weight": 1}),
        base_item(id="b", archetype="boost", targeting="self", hit_response="none",
                  cooldown_s=0, roll={"min_position": 3, "max_position": 8, "weight": 1}),
        base_item(id="c", archetype="trap", travel="ground", hit_response="slow",
                  roll={"min_position": 2, "max_position": 7, "weight": 1}),
    )
    code, out = run(tmp_path, payload)
    assert code == 4
    assert "position 1" in out


@pytest.mark.parametrize("roll", [
    {"min_position": 0, "max_position": 8, "weight": 1},
    {"min_position": 9, "max_position": 9, "weight": 1},
    {"min_position": 5, "max_position": 3, "weight": 1},
    {"min_position": 1, "max_position": 8, "weight": 0},
])
def test_impossible_roll_ranges(tmp_path, roll):
    code, out = run(tmp_path, three(roll=roll))
    assert code == 4
    assert "roll" in out


def test_unknown_vocabulary_is_refused(tmp_path):
    code, out = run(tmp_path, three(targeting="nearest-friend"))
    assert code == 4
    assert "targeting" in out


def test_non_self_item_needs_a_cooldown(tmp_path):
    code, out = run(tmp_path, three(cooldown_s=0))
    assert code == 4
    assert "cooldown_s > 0" in out
