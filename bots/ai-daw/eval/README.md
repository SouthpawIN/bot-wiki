# The fixed 6-prompt eval

`engine-watch` (`bots/ai-daw/loops/engine-watch.md`) says: "For any real
candidate, run the 6-prompt fixed eval and append a row with scores." Until this
directory existed that sentence had no harness behind it, so the loop could not
run by hand and could not be armed. This is the harness.

```bash
python3 bots/ai-daw/eval/harness.py --engine dryrun --out bots/ai-daw/.system/last-eval.json
python3 bots/ai-daw/eval/harness.py --engine auto          # honors the plugin's selection order
python3 bots/ai-daw/eval/harness.py --engine acestep --scores my-scores.json
```

Exit codes: `0` every prompt rendered, `2` unknown engine, `3` engine
unavailable (message names the remedy), `4` a render failed, `5` bad prompt set.

## What is frozen, and what is not

`prompts.json` is the prompt set: six prompts, one per capability axis the
engine table tracks (drums, bass, harmony, lead, vocals, full mix at 2 min).
It carries a `prompt_set_sha256` computed over the prompts, and the run records
that hash. **Two runs are only comparable when the hash matches** — edit the
prompts and every older score becomes a different experiment. Bump `version` in
`prompts.json` when you do.

`harness.py` measures, it does not judge. Per prompt it records: rendered or
not, the error and hint if not, the audio sha256, byte size, duration,
sample rate, channels, peak dBFS, RMS dBFS, `silent` (RMS < -60 dBFS) and
`clipped` (peak > -0.1 dBFS). Those are facts about the file.

The two subjective columns — `adherence` and `musicality` — are emitted as
`null` and stay `null` until a human listens and passes `--scores`. A run that
rendered everything reports `verdict: "unscored - human listen required"`. That
is deliberate: a harness that scores musicality in code is a harness that
lies, and `bot-promote` would then be gating on a fake number.

Scores file shape:

```json
{"scores": [{"id": "drums-groove", "adherence": 4, "musicality": 3, "notes": "steady, no fill"}]}
```

## Determinism (the gate)

Omit `--timings` and the JSON carries no wall-clock and no absolute paths, so a
second run over the same engine is byte-identical — compare sha256 of the two
files. `--timings` exists for ad-hoc profiling and deliberately breaks that
identity; never use it for a gate run.

`--max-duration N` clamps every prompt for smoke tests. A clamped run is not a
gate run either: the 2-minute prompt is where a model's coherence fails, so
score at full duration.

## Why `dryrun`

`dryrun` is ffmpeg tones: not a music model. It is here so the harness itself is
provable without a GPU, weights or an engine account — the shape of the output,
the metric parser and the exit codes are exercised. A run against `dryrun` is
labelled `"engine": "dryrun"` in every row; it is never evidence about a model,
and its scores must stay `null`.
