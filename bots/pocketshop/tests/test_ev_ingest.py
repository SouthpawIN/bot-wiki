"""Step 1 of `ev-discovery` as an executable check: an EV export in, candidates out.

No network, no real market data. One row carries the $269.48 the 2026-12-13 probe
actually saw for Dominaria United's set booster box, to prove the band refuses a
real out-of-band price rather than only a synthetic one.
"""
import json
import pathlib
import sys
from datetime import date, timedelta

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import ev_ingest  # noqa: E402
from ev_ingest import ExportMissing, IngestError, ingest, to_candidates  # noqa: E402

TODAY = date(2026, 12, 13)


def row(name, ev, age=3, product="Set Booster Box"):
    return {"set": name, "product": product, "ev": ev,
            "ev_as_of": (TODAY - timedelta(days=age)).isoformat()}


def export(tmp_path, rows, name="ev.json"):
    path = tmp_path / name
    path.write_text(json.dumps(rows), encoding="utf-8")
    return path


def test_three_in_band_rows_become_sorted_candidates(tmp_path):
    path = export(tmp_path, [row("Alpha", 180.0), row("Beta", 240.0), row("Gamma", 150.0)])
    out = tmp_path / "candidates.json"
    assert ev_ingest.main([f"--export={path}", f"--out={out}", f"--today={TODAY}"]) == 0
    payload = json.loads(out.read_text())
    assert [c["ev"] for c in payload["candidates"]] == [240.0, 180.0, 150.0]
    assert payload["counts"] == {"rows": 3, "candidates": 3, "excluded": 0, "needed": 3}
    assert payload["as_of"] == "2026-12-13"


def test_repeat_run_is_byte_identical(tmp_path):
    path = export(tmp_path, [row("Alpha", 180.0), row("Beta", 240.0), row("Gamma", 199.5)])
    first, second = tmp_path / "a.json", tmp_path / "b.json"
    assert ev_ingest.main([f"--export={path}", f"--out={first}", f"--today={TODAY}"]) == 0
    assert ev_ingest.main([f"--export={path}", f"--out={second}", f"--today={TODAY}"]) == 0
    assert first.read_bytes() == second.read_bytes()


def test_stale_ev_is_excluded_with_a_reason(tmp_path, capsys):
    path = export(tmp_path, [row("Alpha", 180.0), row("Beta", 240.0), row("Old", 200.0, age=31)])
    payload = ingest(path, today=TODAY)
    assert [c["set"] for c in payload["candidates"]] == ["Beta", "Alpha"]
    assert payload["excluded"] == [{"row": "Old — Set Booster Box",
                                    "reason": "EV is 31 days old (limit 30)"}]
    # 2 candidates is not a comparison: refuse rather than promote one box.
    out = tmp_path / "c.json"
    assert ev_ingest.main([f"--export={path}", f"--out={out}", f"--today={TODAY}"]) == 5
    assert not out.exists()
    assert "a comparison needs 3" in capsys.readouterr().err


def test_real_out_of_band_price_is_excluded(tmp_path):
    rows = [row("Dominaria United", 269.48), row("Alpha", 180.0), row("Beta", 240.0), row("Gamma", 160.0)]
    payload = ingest(export(tmp_path, rows), today=TODAY)
    assert "Dominaria United" not in [c["set"] for c in payload["candidates"]]
    assert payload["excluded"][0]["reason"] == "EV 269.48 is outside the 150–250 band"


def test_missing_ev_as_of_refuses_the_file_and_writes_nothing(tmp_path):
    bad = {"set": "Alpha", "product": "Set Booster Box", "ev": 180.0}
    rows = [bad, row("Beta", 240.0), row("Gamma", 160.0)]
    out = tmp_path / "c.json"
    assert ev_ingest.main([f"--export={export(tmp_path, rows)}", f"--out={out}"]) == 4
    assert not out.exists()
    try:
        ingest(export(tmp_path, rows, "again.json"), today=TODAY)
    except IngestError as exc:
        assert "row 1" in str(exc) and "ev_as_of" in str(exc)
    else:
        raise AssertionError("an undated EV was accepted")


def test_future_ev_date_is_refused(tmp_path):
    rows = [row("Alpha", 180.0, age=-2), row("Beta", 240.0), row("Gamma", 160.0)]
    try:
        ingest(export(tmp_path, rows), today=TODAY)
    except IngestError as exc:
        assert "future" in str(exc)
    else:
        raise AssertionError("a future-dated EV was accepted")


def test_non_numeric_ev_is_refused_not_guessed(tmp_path):
    rows = [row("Alpha", "about 180"), row("Beta", 240.0), row("Gamma", 160.0)]
    try:
        ingest(export(tmp_path, rows), today=TODAY)
    except IngestError as exc:
        assert "ev must be a number" in str(exc)
    else:
        raise AssertionError("a prose EV was accepted")


def test_csv_export_is_accepted(tmp_path):
    path = tmp_path / "ev.csv"
    path.write_text("set,product,ev,ev_as_of\nAlpha,Set Booster Box,180.00,2026-12-12\n"
                    "Beta,Set Booster Box,240.00,2026-12-11\nGamma,Set Booster Box,150.00,2026-12-10\n",
                    encoding="utf-8")
    assert ev_ingest.main([f"--export={path}", f"--out={tmp_path / 'c.json'}", f"--today={TODAY}"]) == 0
    assert len(json.loads((tmp_path / "c.json").read_text())["candidates"]) == 3


def test_missing_export_is_its_own_exit_code(tmp_path):
    assert ev_ingest.main([f"--export={tmp_path / 'nope.json'}", f"--out={tmp_path / 'c.json'}"]) == 3


def test_duplicate_set_and_product_is_counted_once(tmp_path):
    rows = [row("Alpha", 180.0), row("alpha", 205.0), row("Beta", 240.0), row("Gamma", 160.0)]
    payload = ingest(export(tmp_path, rows), today=TODAY)
    assert [c["set"] for c in payload["candidates"]] == ["Beta", "Alpha", "Gamma"]
    assert payload["excluded"] == [{"row": "alpha — Set Booster Box",
                                   "reason": "duplicate set+product in this export"}]


def test_candidates_drop_into_restock_math(tmp_path):
    from restock_math import Candidate, compare

    payload = ingest(export(tmp_path, [row("Alpha", 180.0), row("Beta", 240.0), row("Gamma", 150.0)]),
                     today=TODAY)
    candidates = to_candidates(payload)
    assert all(isinstance(c, Candidate) for c in candidates)
    assert candidates[0].ev == 240.0 and candidates[0].ev_as_of == date(2026, 12, 10)
    config = {"sales_tax_rate": 0.08, "sell_fee_pct": 13.25, "sell_fixed_fee": 12.0,
              "ev_realisation_rate": 0.65, "min_net_profit": 20.0}
    out = compare(candidates, config, today=TODAY)
    assert out["winner"] is None and "quote" in out["reason"].lower()
