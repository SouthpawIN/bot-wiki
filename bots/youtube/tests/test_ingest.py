"""Exercises Cutroom's ingest stage — synthetic clips, no recordings, no models.

The loop's gate is three-part (artifact at the predicted path, a repeat that is
byte-identical, and a broken input that reports an error instead of a clean
line), so the refusals are as much the subject here as the happy path: a
zero-byte file and a text file wearing a `.mp4` name are what a broken OBS write
looks like, and neither may be counted as ingested.
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parents[1] / "scripts"))

import ingest  # noqa: E402

NOW = "2026-12-18T18:00:00Z"


def clip(path: Path, *, seconds: float, tone: int, colour: str) -> Path:
    """A tiny A/V recording: colour bars + a sine tone, the shape OBS writes."""
    subprocess.run(
        [
            "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
            "-f", "lavfi", "-i", f"color=c={colour}:s=320x180:r=30:d={seconds}",
            "-f", "lavfi", "-i", f"sine=frequency={tone}:duration={seconds}",
            "-shortest", "-c:v", "libx264", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-ar", "48000", str(path),
        ],
        check=True,
    )
    return path


@pytest.fixture(scope="module")
def recordings(tmp_path_factory: pytest.TempPathFactory) -> Path:
    root = tmp_path_factory.mktemp("incoming")
    clip(root / "obs-001.mp4", seconds=2, tone=220, colour="navy")
    clip(root / "obs-002.mp4", seconds=3, tone=330, colour="darkgreen")
    return root


def run(incoming: Path, work: Path, **kwargs) -> int:
    argv = [str(incoming), "--work-dir", str(work), "--now", NOW]
    if "min_free_gb" in kwargs:
        argv += ["--min-free-gb", str(kwargs.pop("min_free_gb"))]
    return ingest.main(argv)


def test_candidates_are_media_only(recordings: Path) -> None:
    (recordings / "session.sidecar.json").write_text("{}", encoding="utf-8")
    (recordings / ".hidden.mp4").write_text("x", encoding="utf-8")
    names = [path.name for path in ingest.candidates(recordings)]
    assert names == ["obs-001.mp4", "obs-002.mp4"]


def test_ingest_remuxes_and_writes_the_ledger(recordings: Path, tmp_path: Path) -> None:
    work = tmp_path / "work"
    summary = ingest.ingest(recordings, work_dir=work, ledger_path=work / ingest.LEDGER_NAME, now=NOW)

    assert summary["counts"] == {"new": 2, "already_ingested": 0, "refused": 0}
    assert summary["hours_ingested"] > 0
    ledger = ingest.load_ledger(work / ingest.LEDGER_NAME)
    assert [row["source"] for row in ledger["sessions"]] == ["obs-001.mp4", "obs-002.mp4"]
    for row in ledger["sessions"]:
        remuxed = work / row["remuxed"]
        assert remuxed.exists() and remuxed.stat().st_size > 0
        assert remuxed.suffix == ".mkv"
        assert row["duration_s"] in (2.0, 3.0)


def test_repeat_run_writes_nothing_and_is_byte_identical(recordings: Path, tmp_path: Path) -> None:
    work = tmp_path / "work"
    ledger = work / ingest.LEDGER_NAME
    run(recordings, work)
    first = ledger.read_bytes()
    assert run(recordings, work) == 0
    assert ledger.read_bytes() == first
    summary = ingest.ingest(recordings, work_dir=work, ledger_path=ledger, now=NOW)
    assert summary["counts"]["new"] == 0
    assert summary["counts"]["already_ingested"] == 2


def test_same_bytes_under_a_new_name_are_not_ingested_twice(recordings: Path, tmp_path: Path) -> None:
    work = tmp_path / "work"
    incoming = tmp_path / "incoming"
    incoming.mkdir()
    copy = incoming / "obs-001.mp4"
    copy.write_bytes((recordings / "obs-001.mp4").read_bytes())
    ingest.ingest(incoming, work_dir=work, ledger_path=work / ingest.LEDGER_NAME, now=NOW)

    renamed = incoming / "obs-001-copy.mp4"
    renamed.write_bytes(copy.read_bytes())
    summary = ingest.ingest(incoming, work_dir=work, ledger_path=work / ingest.LEDGER_NAME, now=NOW)

    assert summary["counts"] == {"new": 0, "already_ingested": 2, "refused": 0}
    assert len(ingest.load_ledger(work / ingest.LEDGER_NAME)["sessions"]) == 1


def test_zero_byte_file_is_refused_and_writes_nothing(tmp_path: Path) -> None:
    incoming = tmp_path / "incoming"
    incoming.mkdir()
    (incoming / "obs-broken.mp4").write_bytes(b"")
    work = tmp_path / "work"
    summary = ingest.ingest(incoming, work_dir=work, ledger_path=work / ingest.LEDGER_NAME, now=NOW)

    assert summary["counts"]["refused"] == 1
    assert "zero-byte" in summary["refused"][0]["error"]
    assert not (work / ingest.LEDGER_NAME).exists()
    assert run(incoming, work) == 4


def test_text_file_named_like_media_is_refused(tmp_path: Path) -> None:
    incoming = tmp_path / "incoming"
    incoming.mkdir()
    (incoming / "notes.mp4").write_text("not media\n", encoding="utf-8")
    work = tmp_path / "work"
    code = run(incoming, work)

    assert code == 4
    assert not (work / ingest.LEDGER_NAME).exists()


def test_missing_directory_is_an_error_not_an_empty_success(tmp_path: Path) -> None:
    assert run(tmp_path / "absent", tmp_path / "work") == 3


def test_disk_floor_stops_before_anything_is_written(recordings: Path, tmp_path: Path) -> None:
    work = tmp_path / "work"
    assert run(recordings, work, min_free_gb=10 ** 9) == 5
    assert not work.exists()


def test_unreadable_ledger_refuses_instead_of_starting_fresh(tmp_path: Path) -> None:
    work = tmp_path / "work"
    work.mkdir()
    (work / ingest.LEDGER_NAME).write_text("not json\n", encoding="utf-8")
    assert run(tmp_path / "incoming", work) == 3
