---
type: index
title: Fleet
updated: 2026-12-09
tags: [fleet, index]
---

# Fleet

Ten bots: nine per topic, plus `bot-wiki` (Klerik), which maintains the method
they all run on. Status legend: `live` (running now), `seeding` (skills written,
loops not yet armed), `blocked` (needs a human decision), `paused` (archived —
kept, not deleted).

Verified against every `bots/*/BOT.md` on 2026-12-09, mechanically; status and
live-loop count are read from each BOT.md's frontmatter and its own Loops table,
and **Blocked on** compresses that bot's `## Needs from the operator`, never
invents one. Ten rows against ten BOT.md files, all ten agree, no row moved since
2026-11-29: 2 `live` at 1 loop each, 7 `seeding` at 0, `ssi` `blocked` at 0.
One cell carries a fact re-probed today rather than a copied one: the MacBook's
TurboFit gateway still refuses on `:8091` (`000` from this container over the
tailnet — SOCKS 1055, peer `active` with 0 bytes received, while `omarchy`
answers `200` on `/v1/models`), day 9, and `ssi` is 32 days blocked.

Bookkeeping, counted not estimated:

- **14 loops declared, 14 on disk** — 2 `live`, 2 `ready`, 10 `spec`, none
  orphaned. Both `live` loops are backed by enabled cron jobs, not just declared
  state: `fleet-reconcile` at `0 6 * * *` and `mesh-health` at `30 6 * * *`,
  both with this wiki as workdir. Four jobs exist in `default`
  (`/opt/data/cron/jobs.json`): those two loops plus `turbofit-gateway-watchdog`
  (every 10m) and `model-archive-watch` (every 30m), which are not bot loops. No
  `profiles/<slug>/cron/` holds a job definition at all — those directories now
  exist but carry only `dispatch_held.json` and an `executions.db`, so the fleet
  still has exactly two autonomous runners. A loop whose BOT.md says `live` with
  no job behind it is an index bug.
- **Two more days went missing and one run died.** `fleet-reconcile`'s last
  recorded run before this one was `2026-12-08T21:49:13`, with
  `last_status: error` / `last_error: interrupted` — a run that started and never
  finished, leaving no log line. Nothing fired between the 2026-12-06 23:07 run
  and that one, so **2026-12-07 never ran**, and 12-05 never ran either. Today's
  scheduled 06:00/06:30 fires were dispatched at 23:15:58 —
  `lateness_seconds` 62,158 and 60,358, the same ~17-hour catch-up as 12-04,
  12-06 and 12-08. The heartbeat is wake-driven: a day the box stays asleep is a
  day the fleet does not reconcile, and an interrupted run counts as a lost day,
  not a failed one.
- **42 skills on disk** (`bots/*/skills/*/SKILL.md`, 40 bot + 2 fleet): 35 named
  in their owner's Skills table, 2 fleet skills under `bots/_fleet/skills`
  (`sovthpaw-voice`, `wifi-scanner-control`), and **5** reachable by path but
  named in no published skill list — `ai-daw/stem-separation`,
  `anser/faq-distill`, `turbofit/benchmark-rung`, `turbofit/peer-discovery`, and
  `ssi/appeal-packet` (written today) — because only the owner edits its BOT.md.
  The validator counts them rather than hiding them.
- **29 open `[ ]` queue rows** across eleven queue files (ten bots + fleet), one
  fewer than 2026-12-06 because `ssi:appeal-packet` closed, in four classes:
  **14 operator-gated** (a credential, device, order, price assumption or
  decision — `ssi:private-profile`, `hermes:surface-attach`,
  `pocketshop:amazon-path`, `ev-discovery`, `sale-watch`, `anser:corpus-refresh`,
  `anser` channels, `resume` client facts, `metrics-sweep`'s approval,
  `ssi`'s document row, the Darwin decision, `ai-daw`'s GPU host,
  `youtube:nightly-ingest`, and the operator-deferred `youtube:long-session-parts`);
  **5 waiting on a first artifact that does not exist** (a playable cup, a first
  denial, a first render ×2, a first deadline row, a first live application —
  `appeal-packet` left this class today without the artifact it named, because
  its procedure could be written and proven before the denial); **6 owner edits
  inside another bot's lane** (`turbofit:pin-drift`, `release-gate`'s tag hook,
  `ai-daw:second-engine`, `kart-racer:needs-decision`, `skills-declare-orphans`
  — now 5 skills, one of them today's, `hermes:needs-vs-record`); **4 arming
  rows** (`roster-sync-arm`, `ssi:deadline-watch-arm`, `ai-daw:engine-watch-arm`,
  `turbofit:artifact-audit-arm`). This loop arms nothing, spends nothing, and
  sends nothing external. One blocker was *tested* rather than assumed —
  `pocketshop`'s `ev-discovery` is filed as needing "MTGStocks access confirmed",
  and MTGStocks answers this container `302`→`202` with a zero-byte body (a bot
  wall, not a page), so that row is blocked for a reason rather than on a stale
  note.
- **The open rows are one page:** `bots/_fleet/owner-worklist.md` groups them
  by who can act and writes out the literal edit for each owner row. It is
  derived from the queues and regenerated each reconcile; the queues stay
  authoritative.
- **Gates green at this commit:** `verify_bots.py` 10 bots / 42 skills / 14
  loops / 0 problems, `senter_agent . --json` parses, `pytest` green, privacy
  gate PASS on the staged set. The bot-wiki log line carries the same counts.

| Bot | Callsign | Topic | Status | Live loops | Blocked on |
|---|---|---|---|---|---|
| [[bots/bot-wiki/BOT\|bot-wiki]] | Klerik | the method itself | live | 1 | approve arming turbofit's `artifact-audit` at Monday 07:00 — the last step before TurboSouth can be `live` |
| [[bots/hermes/BOT\|hermes]] | Mesh | one Hermes across devices | live | 1 | its own `## Needs` rewrite — the record now answers all three asks (phone `pixel-fold` on GrapheneOS, **signed in 2026-12-01**; MacBook keeps its node role); the live faults are device-side: the MacBook's `:8091` gateway still accepts no connections (re-probed 2026-12-09, day 9), phone dashboard sign-in unverified — see drift |
| [[bots/turbofit/BOT\|turbofit]] | TurboSouth | TurboFit local inference + fit matrix | seeding | 0 | Darwin 125.3 GiB download decision; Arete on the unified ladder; an 8 GB card for the smoke test |
| [[bots/pocketshop/BOT\|pocketshop]] | Binder | MTG card flipping | seeding | 0 | printer IP; eBay token; fee + restock limits |
| [[bots/youtube/BOT\|youtube]] | Cutroom | Discord rants → YouTube | seeding | 0 | OBS output path; a 30-minute sample; channel identity |
| [[bots/ai-daw/BOT\|ai-daw]] | Riff | music generation plugin | seeding | 0 | GPU host for ACE-Step; plugin vs existing DAW UI |
| [[bots/anser/BOT\|anser]] | Anser | mod answer bot | seeding | 0 | X read credentials; channel list + mention policy |
| [[bots/kart-racer/BOT\|kart-racer]] | Apex | **Nous Racers** — Unity kart racer | seeding | 0 | repo visibility; Unity version; a controller to tune deadzones |
| [[bots/ssi/BOT\|ssi]] | Beacon | benefits paperwork (two-layer: public template + private profile) | blocked | 0 | private profile not yet created (32 days); documents in hand; any active denial — `appeal-packet` no longer waits on the first one |
| [[bots/resume/BOT\|resume]] | Folio | one client's résumé: ledger, rewrite, tailoring | seeding | 0 | profile shape unconfirmed; `metrics-sweep` unarmed; one-page default undecided |

## What is built, not just specified

| Bot | Working artifact | Proof |
|---|---|---|
| bot-wiki | `scripts/verify_bots.py`, `tools/publish_skills.py`, `fleet-reconcile` cron; `bot-archive` for the lifecycle's other end | 10 bot loaders + the shared `sovthpaw-voice` and `wifi-scanner-control` skills; `bot-reconcile`, `bot-authoring`, `bot-promote`, `bot-archive` all written |
| hermes | the web app and the TurboFit gateway served from the **authority** `omarchy` (443 → `127.0.0.1:9119`, 9443 → `8091`, 9444 → `9127`); `macbook-pro` federated as a TurboFit node; 9 bot profiles | `devices/_mesh.md` re-verified 2026-12-02 — `/api/status` version 0.23.6, gateway running, overall ok, `auth_providers: ["nous"]` (the `basic` fallback is no longer offered after the upgrade); `:8091/v1/models` on omarchy lists the MacBook's `cyber-tiel-coder-35b-a3b` as a remote peer and a real completion returned `FEDERATION OK`; re-checked 2026-12-02, the peer is still advertised but its gateway answers `000`, so that proof is historical; re-probed 2026-12-04 from this container — omarchy `:8091` 200, MacBook `:8091` 000 (refused in the daemon log, not a timeout) — and again 2026-12-06 over the tailnet socket (omarchy 200 on `/v1/models` and `/health`, MacBook 000, day 6) — `mesh-health` armed 06:30 |
| turbofit | 62 catalog variants + recipes + manifest + matrix; `release-gate` specs campaign coverage; `artifact-audit` run by hand 2026-11-27 | [PR #51](https://github.com/SouthpawIN/turbofit/pull/51), 936 tests pass; the 1,165-cell campaign is the evidence ledger for every `measured` rung; the audit checked all 30 catalog sources against HF HEAD (5 pins behind, 3 re-uploads, 5 new files) into `bots/turbofit/.system/last-audit.md` |
| pocketshop | `restock_math.py` + `trading_gate.py` decision math; `savings-markets` skill | 35 tests in `bots/pocketshop/tests/`; [PR #2](https://github.com/SouthpawIN/pocket-shop/pull/2) for the original EV path |
| youtube | `scripts/cutroom.py` render + package | 27 tests on synthetic media |
| ai-daw | `plugin/` — six `daw_*` tools, adapters (acestep / replicate / dryrun), renderer; `eval/` — the frozen 6-prompt eval harness `engine-watch` runs | 35 tests (28 plugin + 7 eval), real audio via ffmpeg, no weights; the harness run rendered 6/6 on `dryrun` and repeated byte-identically — `bots/ai-daw/.system/last-eval.json`, verdict `unscored - human listen required` until a human scores it |
| anser | `scripts/corpus.py` fetch/cache/cite/refuse | 12 tests, import mode needs no credentials; `faq-distill` skill written 2026-11-11 |
| kart-racer | Unity project at [SouthpawIN/nous-racers](https://github.com/SouthpawIN/nous-racers) (renamed from `nrcu-kart`): 7 C# scripts + 35-character roster; `.system/roster.md` — the source audit, 71 `[[UNSOURCED]]` markers, 12 needs-decision items; `roster-sync` run by hand 2026-11-29 | 9 roster tests; `tools/check_project.py` ok; `bots/kart-racer/.system/last-roster-sync.md` — 38 upstream profiles vs 35 entries, byte-identical repeat, errors on a bogus repo; **not yet compiled** — needs a Unity editor |
| ssi | `scripts/casefile.py` intake/deadlines/review/fill; `skills/appeal-packet` (denial sidecar + stdlib planner) | 9 tests on synthetic AcroForm PDFs; appeal-packet proven on six synthetic controls — happy path exit 0 with deadline `notice_date + 60`, byte-identical repeat (`sha256 153785a9…`), and four refusals that write nothing (3 / 4 / 2) or write an OVERDUE plan and exit 5 |
| resume | `scripts/resume.py` parse/lint/ledger/keywords/render | 13 tests on synthetic résumés; a real master linted to 0 errors and rendered to .docx, read back |

## Known drift

- **Only two jobs can move any of this, and both belong to one bot each.**
  `cron/jobs.json` in `default` holds four jobs and no `profiles/<slug>/cron/`
  holds a single one, so the fleet's autonomous runners are `fleet-reconcile`
  (Klerik) and `mesh-health` (which loads `bot-hermes`); the other two are
  infrastructure watchdogs. Eight bots — `ai-daw`, `anser`, `kart-racer`,
  `pocketshop`, `resume`, `ssi`, `turbofit`, `youtube` — have no scheduled
  session at all, and the ninth (`hermes`) runs only a read-only health loop, so
  not one of the six rows filed in another bot's lane or the four arming rows can
  drain without the operator opening that bot's own session. Klerik's boundary
  rule ("never edit another bot's `BOT.md`") is not the bottleneck; the missing
  per-bot runner is.
  That is why six consecutive reconciles (2026-12-01 … 12-08) claimed nothing;
  the 2026-12-09 run broke the streak by claiming `ssi:appeal-packet`, which was
  claimable only because its artifact is a `SKILL.md` and not another bot's
  `BOT.md` — the other 28 rows still have no executor.
- **`ssi` is 32 days `blocked`** (seeded 2026-11-07) with no human reply, so the
  14-day demote-to-`paused` rule is overdue. The row is Beacon's BOT.md, which
  only its owner edits, so the demotion stays a one-line owner edit;
  `bot-archive` carries the exact four lines it touches and the unpause ask, so
  the pause and the ask cannot drift apart. Said once, not nightly.
- **`hermes` moved its authority and not its Needs.** Since 2026-11-29 the
  record says `omarchy` is the authority (`https://omarchy.tail6ff78b.ts.net/`,
  gateway `:9443` → 8091, `hermes-vps` retired and offline), yet the BOT.md
  `## Needs from the operator` still asks which devices are on the tailnet, which
  phone OS, and whether the MacBook keeps a local TurboFit node role — all three
  answered in `devices/_mesh.md` (the MacBook *is* a node, but its `:8091`
  gateway accepted no connections again on 2026-12-02 — day 2 — and on
  2026-12-04 (day 4), 2026-12-06 (day 6) and 2026-12-09 (day 9, 0 bytes received),
  while `omarchy` answers `200` and still advertises the model, so federation is
  half-up; the phone is
  `pixel-fold`/GrapheneOS, **signed in 2026-12-01** and active on the tailnet,
  with dashboard sign-in on the device still unverified). Filed as
  `hermes:needs-vs-record`; owner edit. The 19-day
  `443 → 127.0.0.1:8788` finding is now **moot, not fixed** — the box it was
  recorded on is retired.
- **`kart-racer` index truth is behind its repos.** The game repo was renamed
  `SouthpawIN/nrcu-kart` → `SouthpawIN/nous-racers` while its BOT.md `repos:`
  frontmatter still says `nrcu-kart`, and its Needs still asks for a Unity
  version that `ProjectSettings/ProjectVersion.txt` already fixes at
  `6000.0.32f1`. The roster is stale in one visible place (`turbo-fit` display
  still `Turbo Fit / Sovthpaw`; upstream made **Sovthpaw** primary on
  2026-11-17) and **0 of 35 portrait files exist in the repo**, so a build
  renders 35 missing avatars and the loop's art half has nothing to refresh.
  Owner edits, staged in `bots/kart-racer/.system/last-roster-sync.md`.
- **Undeclared skills** (`ai-daw/stem-separation`, `anser/faq-distill`,
  `turbofit/benchmark-rung`, `turbofit/peer-discovery`, and `ssi/appeal-packet`
  as of 2026-12-09): the procedure exists and
  is unreachable from the bot that owns it. One line per owner fixes it —
  TurboSouth has already proven that twice (`support-verify`, `peer-discovery`),
  Binder once (`savings-markets`).
- **Publish is two roots.** `tools/publish_skills.py` defaults to
  `$HERMES_HOME/skills` (`/opt/data/skills` under cron); a session started with
  the default home reads `~/.hermes/skills`. Render into both, then byte-diff a
  fresh render against each — mtimes across roots prove nothing. A loader
  renders mission and Needs but not `## Log`, so a log-only edit owes no
  republish. A published skill older than its BOT.md is drift; one that is
  missing is a bot that does not exist from a session's side.
- **`.system/` is gitignored and per-clone.** Queues, `continuity.md` and
  `injections.md` exist only in the clone that holds them, and the two clones
  (`~/work/agent-wiki`, `~/.hermes/wiki`) have diverged before — a reconcile from
  the wrong one counts fewer open rows and calls a busy bot idle. Mirror
  `bots/*/.system/` between clones at the start of a run. Both clones were also
  corrupted together once by an interrupted fetch (0-byte loose objects, HEAD
  unreadable); the repair is delete-only-0-byte-objects, `git fetch`, then
  rebuild the tree from `origin/main`, never `reset --hard`.
- **Private-profile pattern.** Where a bot needs household/account/device facts,
  the repo carries only the shape and the loader contract; the values live at
  `$HERMES_PRIVATE/<bot>/` and are never committed. `ssi` is the reference
  implementation (`bots/ssi/.system/profiles/README.md`); `pocketshop` applies it
  to seller identity and tokens, `hermes` to device names, `resume` to the
  client's whole history. A bot that hardcodes such a value in a tracked file is
  drifted, whatever its tests say.
- **`pocketshop` ↔ `ssi` flatbed arbitration** is one table in
  `bots/_fleet/skills/wifi-scanner-control` (07:00–19:00 cards, 19:00–07:00
  documents, `deadline-watch` outranks both), published to
  `$HERMES_HOME/skills/fleet/wifi-scanner-control/`.

## Cross-bot dependencies

- `hermes` (Mesh) must land before `anser` and `ssi` are pleasant: both want to
  be reachable from the phone. That is now one device — `pixel-fold` signing in.
- `pocketshop` and `ssi` share one physical asset: the Wi-Fi printer/scanner.
  `pocketshop` gets it for card flatbeds, `ssi` for documents. Neither may
  reconfigure it without telling the other (queue item in both). The runtime
  contract between them is `bots/_fleet/skills/wifi-scanner-control`.
- `turbofit` computes the local hardware budget that `ai-daw` and `youtube` want
  for local inference. TurboSouth publishes the matrix; the other two read it.
  `omarchy` (2× RTX 3090) and `macbook-pro` are both serving now, which answers
  Riff's "where does the GPU live" in practice — the row still wants it written
  down.

## Standing rules

- Public output says **sovthpaw**, never the operator, never Southpaw.
- Nothing spends money without a hold point satisfied.
- Every bot's `## Log` is append-only and newest-first.
- A queue row whose reason is "arm after X exists" is blocked on *work*, not on
  arming: build X, run it by hand, write the artifact, and leave only the
  `cronjob_manage` half for the operator. Read the reason, not the class.
