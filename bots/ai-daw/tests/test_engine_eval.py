"""The `engine-watch` eval harness (bots/ai-daw/eval/harness.py).

What these tests hold:

* the prompt set is frozen at six and any other size is refused, because scores
  are only comparable across runs of one prompt set;
* a run over `dryrun` renders every prompt, measures it, and stays `unscored`
  until a human fills the subjective columns - the harness never passes itself;
* two runs are byte-identical, which is the gate `bot-promote` asks of a manual
  run;
* an unknown or unavailable engine is an error with a remedy, not a clean run.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

PLUGIN = Path(__file__).parents[1] / "plugin"
EVAL = Path(__file__).parents[1] / "eval"
sys.path.insert(0, str(PLUGIN))
sys.path.insert(0, str(EVAL))

import harness  # noqa: E402
from daw.adapters import Artifact, Capabilities, EngineBase  # noqa: E402

requires_ffmpeg = pytest.mark.skipif(
    not harness.shutil.which("ffmpeg"), reason="dryrun needs ffmpeg on PATH"
)


def test_prompt_set_is_frozen_at_six():
    prompt_set = harness.load_prompts()
    assert len(prompt_set["prompts"]) == 6
    assert len(prompt_set["prompt_set_sha256"]) == 64
    assert len({row["id"] for row in prompt_set["prompts"]}) == 6
    assert [row["instrument"] for row in prompt_set["prompts"]][:5] == [
        "drums", "bass", "harmony", "lead", "vocals"]


def test_prompt_set_of_wrong_size_is_rejected(tmp_path):
    bad = tmp_path / "prompts.json"
    bad.write_text(json.dumps({"prompts": [
        {"id": "a", "instrument": "drums", "duration_s": 1, "prompt": "x"}]}))
    with pytest.raises(ValueError, match="exactly 6"):
        harness.load_prompts(bad)


@requires_ffmpeg
def test_dryrun_run_renders_every_prompt_and_stays_unscored(tmp_path):
    out = tmp_path / "run.json"
    code = harness.main(["--engine", "dryrun", "--max-duration", "1",
                         "--workdir", str(tmp_path / "renders"), "--out", str(out)])
    assert code == 0
    result = json.loads(out.read_text())
    assert result["engine"] == "dryrun"
    assert result["summary"]["prompts"] == 6
    assert result["summary"]["rendered"] == 6
    assert result["summary"]["failed"] == 0
    assert result["summary"]["verdict"] == "unscored - human listen required"
    for row in result["rows"]:
        assert row["ok"], row["error"]
        assert row["metrics"]["present"] is True
        assert row["metrics"]["rendered_s"] == pytest.approx(row["requested_s"], abs=0.25)
        assert row["metrics"]["rms_dbfs"] is not None
        assert row["metrics"]["silent"] is False
        assert row["scores"] == {"adherence": None, "musicality": None, "notes": ""}


@requires_ffmpeg
def test_two_runs_are_byte_identical(tmp_path):
    first, second = tmp_path / "a.json", tmp_path / "b.json"
    for out, work in ((first, "a"), (second, "b")):
        assert harness.main(["--engine", "dryrun", "--max-duration", "1",
                             "--workdir", str(tmp_path / work), "--out", str(out)]) == 0
    assert first.read_bytes() == second.read_bytes()


def test_unknown_engine_exits_2_and_names_the_known_ones(capsys):
    assert harness.main(["--engine", "bogus-9000"]) == 2
    err = capsys.readouterr().err
    assert "unknown engine 'bogus-9000'" in err
    assert "dryrun" in err


def test_unavailable_engine_is_an_error_not_a_pass(monkeypatch, tmp_path, capsys):
    class Down(EngineBase):
        name, model, install_hint = "down", "down-1", "start the server"

        def capabilities(self):
            return Capabilities(duration_s=1.0, vocals=False, stems=False,
                               bpm_key_conditioning=False, local=True, license="MIT")

        def available(self):
            return False, "no server answered"

        def generate(self, request):  # pragma: no cover - must not be reached
            return Artifact(ok=True, engine=self.name, model=self.model)

    import daw.adapters as adapters
    monkeypatch.setattr(adapters, "resolve", lambda name, registry=None: Down())
    monkeypatch.setattr(adapters, "availability", lambda engine: (False, "no server answered"))
    code = harness.main(["--engine", "down", "--workdir", str(tmp_path)])
    assert code == 3
    assert "no server answered" in capsys.readouterr().err


def test_human_scores_merge_and_flip_the_verdict(tmp_path):
    result = {"rows": [{"id": "a", "scores": {"adherence": None, "musicality": None, "notes": ""}},
                       {"id": "b", "scores": {"adherence": None, "musicality": None, "notes": ""}}],
              "summary": {"scored": 0, "verdict": "unscored - human listen required"}}
    scores = tmp_path / "scores.json"
    scores.write_text(json.dumps({"scores": [
        {"id": "a", "adherence": 4, "musicality": 3, "notes": "hook is there"}]}))
    merged = harness.apply_scores(result, scores)
    assert merged["rows"][0]["scores"] == {"adherence": 4, "musicality": 3, "notes": "hook is there"}
    assert merged["summary"]["scored"] == 1
    assert merged["summary"]["verdict"] == "partially scored - human listen required"
