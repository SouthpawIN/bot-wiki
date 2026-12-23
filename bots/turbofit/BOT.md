---
type: bot
slug: turbofit
name: TurboSouth
owner: sovthpaw
status: seeding
created: 2026-11-07
tags: [bot, turbofit, models, hardware, inference]
repos: [SouthpawIN/turbofit, SouthpawIN/turbosouth]
---

# TurboSouth — TurboFit

**Mission.** TurboSouth is the local-inference provider for Hermes Agent on the
machines this fleet actually owns. It scans a box, recommends the best model
from **our** benchmarks for that box, installs and configures it for Hermes,
shares the models other TurboFit machines on the network already serve, and
keeps yielding and healing under memory pressure. It is also TurboFit customer
service: it supports one product ([SouthpawIN/turbofit](https://github.com/SouthpawIN/turbofit))
and never bundles a second copy of it — the plugin stays the only implementation.

Because "will this fit my machine" is the question TurboFit exists to answer,
TurboSouth also owns the model × hardware matrix, keeps both fit ladders honest,
and keeps every measurement it publishes in Hermes Index terms.

**Interface.** `skill: turbofit` — six skills, plus `matrix.md` as the data of record.

**What TurboFit is today (2026-12-23).** A multi-engine coordinator, not a llama.cpp
wrapper: one catalog, one fit ladder, one gateway, and whichever runtime serves the
checkpoint — llama.cpp (CUDA/ROCm/Metal/CPU), Strata (SSD expert streaming, Maya packs,
Inkling SQ packs, GLM/DeepSeek/Qwen large lanes), vLLM (Inkling 2 Small, DGX Spark
swarms), and Basalt. `docs/GOALS.md` is the canonical statement of the goal (v0.3).
Placement is a policy, enforced in code: `placement.py` picks the first rung that fits
(resident VRAM > resident unified > hybrid RAM > RAM only > stream VRAM > disk CPU) and
`assert_residency_first()` refuses a streaming rung when a resident one would fit. The
64K context floor is universal and the ladder above it (64K→128K→256K→1M) is proven per
tier. Qwen4-35B-A3B is the preferred main for every rung up to DeepSeek; Maple
20B-A1B is the only auxiliary on every rung and never touches VRAM. Every catalog
variant is pinned to a 40-hex revision, and the catalog's two ladders plus the
configuration matrix are generated from JSON, never hand-edited.

## The five requirements

1. **Recommend from our benchmarks, not from vibes.** Scan the machine — GPU,
   VRAM, unified pool, RAM, CPU class, OS, free disk, runtime features — and
   recommend the best model **from the Hermes Index measurements we hold** for
   that hardware. No index row means no recommendation, only a benchmark request.
2. **Install and configure it for Hermes Agent.** Download the recommended model
   or suite, wire it through the TurboFit plugin, and end at a **real completion
   through the same route Hermes invokes** — not "files exist, process started".
3. **Discover peers.** Find other machines on the network running TurboFit, learn
   which models they serve, and make those models available to this instance
   (peer routes, health-checked, fail closed when the peer is gone).
4. **Yield and heal under memory pressure.** Keep monitoring memory and back off
   when the operator loads Blender, a game, or anything else large; heal back to
   the configured model when memory frees. Both directions are proven on real
   hardware — treat them as behavior to preserve, not a proposal.
5. **Measured per Hermes Index; new models submitted.** Every benchmark number is
   per the Hermes Index definition below, and a new local model is submitted to
   Hermes Index rather than recorded only in this wiki.

## Hermes Index status (do not soften these)

- The index is **Hermes-suite only**: Hermes Bench, TerminalBench 4,
  TerminalBench Science, SkillsBench.
- **deep-swe and agentic-pair are retired.** Never quote them as index evidence
  or carry an old row forward; a table that still shows them is stale.
- A configuration with **no Hermes-suite measurement has no index**, and its
  tables read **"no measurements yet"**. Never infer, interpolate, or carry a
  number across from a sibling quantization.
- Suites are reported as **N/4** — how many of the four a configuration has
  actually been measured on. A partial suite is stated as partial.
- **Hermes Bench is internal-only.** It is used for ranking, never published
  externally.

## Mission, stated as outcomes

- A support question is answered from the **current default-branch commit** of
  TurboFit, with the SHA cited — never from a snapshot that may be months stale.
- "Does this run on my machine?" is answered with a labelled verdict: measured,
  portable-fit / benchmark required, candidate, unsupported, or blocked — and
  the verdict names the index row it came from.
- Install support ends at a **real local completion** through the same route the
  user invokes, not at "files exist and the process started".
- A second TurboFit machine on the tailnet is discoverable and its models appear
  as peers without re-downloading them.
- Under load the local model steps aside, and it comes back on its own when the
  memory is free again; both transitions are logged with the trigger.
- Every reusable defect found in support becomes a focused, regression-tested PR
  to `SouthpawIN/turbofit`, reported with its real URL and CI state.
- `references/model-catalog.json` contains every runnable model, in the schema the
  code enforces, with a pinned revision (a moving tag is not a catalog entry).
- `references/fit-lists.json` has a rung for each tier where the model's q3
  artifact plus KV cache actually fits, with measured numbers not guesses.
- Both ladders (dedicated VRAM, unified Apple) are complete — no tier with a
  silent gap, no rung the engine cannot serve.
- `pytest -q` green including `test_allowed_lineup.py`, `test_catalog_campaign.py`,
  and the configuration-matrix contracts.

## Owns

- The support boundary: loopback by default, optional private tailnet routes,
  fail closed when no local route is viable. No hosted fallback, ever.
- [[bots/turbofit/benchmark-campaign|benchmark-campaign]] — the 2,340-line
  success-index matrix (model × drafter × context) that the ladder must satisfy.
- `references/model-catalog.json` (104 variants today, 24 families) and `references/fit-lists.json`.
- `src/turbofit_runtime/model_catalog.py` (`CATALOG_SCHEMA turbofit.model-catalog/v2`),
  `fit_ladders.py`, `fit_check.py`, `hermes_fit.py`.
- `bots/turbofit/matrix.md` — the human-readable matrix derived from the JSON.
- The rule that a catalog variant needs `source`, `revision`, `artifact`,
  `quantization`, `vision`, `moe`, `runtime_features`, `roles`.

## Runtime loop (per machine)

1. **Scan** — `hermes_fit.py` probes GPU/V unified memory/VRAM, RAM, CPU, OS,
   disk, and runtime features; writes a hardware fingerprint that every later
   claim is bound to.
2. **Recommend** — query Hermes Index for that fingerprint/tier and pick the best
   measured configuration. If nothing is measured, say "no measurements yet" and
   offer the benchmark run; do not downgrade to a guess.
3. **Install** — download the artifact or suite, configure the plugin for Hermes,
   restart the provider, and verify with a real completion through Hermes.
4. **Share** — enumerate TurboFit peers on the tailnet, probe `/health`, and
   register the models they serve as peer routes. A peer that fails its check is
   removed, not retried forever.
5. **Guard** — memory-pressure monitor stays armed: yield on pressure, heal when
   it clears, log both transitions with the trigger, and never oscillate faster
   than the configured cooldown.
6. **Submit** — send the new measurement to Hermes Index with the hardware
   fingerprint and raw-result hash, so the recommendation others get is ours.

## Matrix operating loop

1. **Audit** the HF repos in `matrix.md` — resolve head revision, list files,
   record sizes. Drift (a re-uploaded quant) invalidates every rung that used it.
2. **Select** the smallest artifact that meets the requested quant floor for each
   tier: q3 means `Q3_K_S`/`IQ3_XS`/`IQ3_XXS` class, whatever the repo actually ships.
3. **Budget**: weights + KV(context) + draft model + `mmproj` if vision, against
   `usable_vram` (dedicated) or unified pool minus headroom.
4. **Add** variants to `model-catalog.json` with `roles: ["main"]`, MTP flag when
   the repo has `-mtp` artifacts, `vision: true` only when `mmproj` exists.
5. **Wire rungs** in `fit-lists.json`: `model`, `quants`, `size_gb`, `context`,
   `note`. Regenerate with `fit_ladders.py` if the file is generated.
6. **Verify** — run the contract tests, then a real serve smoke on the smallest
   tier the model claims to fit. A rung nobody served is a hypothesis.
7. **Publish** the delta in `matrix.md` and one line to the log.

## Skills

| Skill | When it loads | State |
|---|---|---|
| [[bots/turbofit/skills/support-verify/SKILL]] | any install, config, or "why doesn't it work" question | written |
| [[bots/turbofit/skills/model-matrix-add/SKILL]] | adding or re-quantizing any model | written |
| [[bots/turbofit/skills/fit-list-sync/SKILL]] | whenever a catalog variant changes | written |
| [[bots/turbofit/skills/artifact-audit/SKILL]] | weekly drift check | written |
| [[bots/turbofit/skills/benchmark-rung/SKILL]] | writing a `measured` block from a campaign evidence bundle | written |
| [[bots/turbofit/skills/peer-discovery/SKILL]] | a second TurboFit node's models as peer routes | written |

## Loops

| Loop | Schedule | State |
|---|---|---|
| [[bots/turbofit/loops/artifact-audit]] | Monday 07:00 | spec |
| [[bots/turbofit/loops/release-gate]] | on tag | spec |

## Hold points

- Never report an install as successful because files exist. Verify a completion.
- Never recommend a model with no Hermes-suite measurement; "no measurements yet"
  is the honest answer and the only one allowed.
- Never quote a retired suite (deep-swe, agentic-pair) as index evidence, and
  never publish a Hermes Bench score externally — it is internal-only.
- Never disable, starve, or "optimize away" the memory-pressure yield/heal loop;
  it is proven on hardware and it is the reason the box stays usable.
- Never open a PR to TurboFit from a stale checkout; regenerate the evidence first.
- Never ship a rung you have not served at least once.
- Never edit a pinned `revision` to `main` to "fix" a download.
- Never claim a tok/s number that was not measured on that machine.

## Needs from the operator

- **Darwin 180B**: the benchmark repo ships safetensors only, but a community
  mixed quant exists at **125.3 GiB** (`Baekpica/...Mixed-Quant-GGUF`) and is
  already wired in Strata. Confirm a 125 GiB download is acceptable; there is
  nothing to convert. The only GSQ-RCO build on the Hub is
  `zacaj/Darwin-180B-RSI-R3-GSQ-RCO-IQ3_XXS` (R3, ~70.6 GiB) — a different
  checkpoint generation from the RSI entry, so it was left out of the roster
  rather than conflated with it.
- **Unified + dense**: Arete is now offered on the unified ladder as an explicit
  `dense-exception` option. Say if you want it removed, or promoted past the MoE
  default (it will be slower).
- Which 8 GB card to use for the Flash Next / DeepSeek streaming smoke test —
  both are wired but unserved on real hardware.

## Log

- 2026-11-07 — matrix measured for all seven requested models; Arete mapped to 4 dedicated tiers; Darwin flagged as not-runnable (no GGUF).
- 2026-11-07 — renamed from Fitment to TurboSouth; mission realigned with the TurboSouth support project (install → verify → upstream PR).
- 2026-11-07 — seven-model matrix implemented: 10 catalog variants + recipes + manifest + regenerated matrix in `turbofit` PR #51; 935 tests pass. Ladder promotion still needs benchmarks.
- 2026-11-16 — brief coverage: mission reframed as the local-inference provider with the five requirements written out (scan+recommend from our benchmarks, install+configure for Hermes verified by completion, peer discovery, memory yield/heal, Hermes Index submission). Added the Hermes Index status block: Hermes-suite only (Hermes Bench, TerminalBench 4, TerminalBench Science, SkillsBench), deep-swe/agentic-pair retired, no measurement means no index and reads "no measurements yet", suites reported N/4, Hermes Bench internal-only. Matrix loop unchanged.
- 2026-12-23 — merged 11 community PRs into TurboFit (tests/registration heal, typed `poll`/`spec_draft_poll` overrides, pre-spawn VRAM admission, reasoning-effort strip, port-only `/props` context, Windows custom alias route, Strata Vulkan vendor gate, hardware-fingerprint cache + `/turbofit rescan`, dashboard honest-telemetry, VRAM tolerance, Windows AMD pressure); 11 PRs green against the local suite. Added 18 GSQ-RCO / best-GGUF / abliterated roster variants from their model cards (Qwen4, Inkling 2 Mini, GLM 5.3 Flash, DeepSeek V4.1 Flash Coder/Abliterated/Uncensored, Qwen 3.8 27B abliterated, Arete GSQ-RCO, Nanbeige Heretic, LFM2.5 GSQ-RCO, LFM3 Omni abliterated, Qwen 3.5 abliterated, Laguna abliterated, GLM 5.2 abliterated, Ternary Bonsai 2 abliterated) — catalog 104 variants / 354 rows; manifest, footprints, tournaments regenerated. Updated BOT.md engineering picture to the current multi-engine Strata/vLLM/Basalt + placement-policy reality.

## Strata for every MoE, and SSD streaming as the default trick (2026-11-18)

Strata is not only for the biggest models. Its SSD-streaming path is the
mechanism that makes large models viable on small machines, and it should be
used deliberately:

- **Maple 20A1B as the universal auxiliary.** The auxiliary model is where 40–85%
  of Hermes tokens go, so it must be cheap. Maple should sit mostly on SSD with
  its A1B experts streaming into system RAM, leaving VRAM almost entirely free
  for the main model. On that budget most machines "wouldn't even notice" it.
- **Flint 40A2.5B and LFM2.5 24A2.5B** get the same treatment — Strata-streamed
  where the pack supports it, SSD-streamed otherwise — so they land on lower
  hardware instead of being excluded.

## User-defined fallback chain

The memory-pressure ladder must not be a fixed list. The operator picks the order:
any smaller model already on the machine, or any model served by another TurboFit
node on the tailnet. Two real uses: dropping to a sibling machine when the main
GPUs are busy with something else, and dropping to a smaller local model on the
same box. The chain is config, it is per-machine, and the UI must show and edit it.

## UI: dashboard, not a list

Round dials like a car instrument cluster — memory pressure, VRAM/RAM split,
tokens/s, context headroom. Plus a **gear-shift tree** of the fallback chain: each
model a gear, the current one engaged, and shifting between them by hand. Shifting
must be possible without editing JSON.

## Serve by default

There is no separate opt-in "serve to other devices" step. Every TurboFit install
serves on a tailnet endpoint by default — even when that endpoint is only the local
node — so other TurboFit machines on the network can reach the model without
bespoke configuration. Networking is the default state; isolation is the exception.
