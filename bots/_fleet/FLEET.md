---
type: index
title: Fleet
updated: 2026-12-20
tags: [fleet, index]
---

# Fleet

Ten bots: nine per topic, plus `bot-wiki` (Klerik), which maintains the method
they all run on. Status legend: `live` (running now), `seeding` (skills written,
loops not yet armed), `blocked` (needs a human decision), `paused` (archived —
kept, not deleted).

Verified against every `bots/*/BOT.md` on 2026-12-20, mechanically; status and
live-loop count are read from each BOT.md's frontmatter and its own Loops table,
and **Blocked on** compresses that bot's `## Needs from the operator`, never
invents one. Ten rows against ten BOT.md files, all ten agree: 2 `live` at 1 loop
each, 7 `seeding` at 0, `ssi` `blocked` at 0. No BOT.md's status or Loops table
has moved since 2026-12-16; the only BOT.md writes since then are `## Log` lines
(bot-wiki and hermes, both 12-18), which no loader renders.

**The mesh was re-measured today, and the `:1055` claim this file carried on 12-17
and 12-18 was wrong — the SOCKS relay answers.** Through it, 2026-12-20 23:40:
`https://omarchy.tail6ff78b.ts.net/` answers **302** (the web app is up, auth
required) and `/api/status` reports Hermes **1.0.8+117** (`release_date
2026.9.24`, up from 1.0.5) with `overall: degraded` — `gateway: ok` but `state:
draining`, `dashboard: degraded` with 1 unhandled error, `storage` and `platforms`
ok (1 configured, 1 connected). `:9443/v1/models` answers **502** and `:9444`
**000**, and `root` over `omarchy-ssh` shows `turbofit-controller`,
`turbofit-gateway` and `turbofit-strata` all **inactive** with `Result=success`:
the same clean stop of 12-16 17:46, now four days old. So the authority's Hermes
is fine and its TurboFit provider is off — restarting it is a device-side action,
not a re-login. Tailnet roster as the daemon holds it: `omarchy` **active**,
`christophers-macbook-pro` **idle, tx 1512 rx 468** (signed in),
`pixel-fold` offline **6 d**, `surface-duo-2` offline 4 d, `chriss-s10` 40 d,
`pixel-fold-1` listed with no reason, `hermes-vps` offline (retired). The daemon
also warns it cannot reach the coordination server, so the roster may lag.

Bookkeeping, counted not estimated:

- **14 loops declared, 14 on disk** — 2 `live`, 2 `ready`, 10 `spec`, none
  orphaned. Both `live` loops are backed by enabled cron jobs, not just declared
  state: `fleet-reconcile` at `0 6 * * *` and `mesh-health` at `30 6 * * *`,
  both with this wiki as workdir. One schedule is implemented in code:
  `nightly-ingest`'s step 1 runs (`bots/youtube/scripts/ingest.py`) but the loop
  stays `spec` until its 02:00 job is armed. Four jobs exist in `default`
  (`/opt/data/cron/jobs.json`): those two loops plus `turbofit-gateway-watchdog`
  (every 10m) and `model-archive-watch` (every 30m), which are not bot loops. No
  `profiles/<slug>/cron/` holds a job definition, so the fleet still has exactly
  two autonomous runners. A loop whose BOT.md says `live` with no job behind it
  is an index bug.
- **The two missing slots are a stopped box, not a skipped job.** `uptime -s`
  reads **2026-12-20 23:17**, and `model-archive-watch`'s last tick was
  **12-18T23:46**, so this container was down for roughly 48 h. Both runners'
  stamps agree: `fleet-reconcile` `last_run_at 12-18T18:25` (`ok`) with
  `next_run_at` already **12-21T06:00**, `mesh-health` `12-18T18:33` due
  `12-21T06:30` — 12-19 and 12-20 06:00 had no scheduler to fire them. The
  earlier "fifth consecutive missed slot" bullet read the stamps right and the
  cause wrong: a lost day here is a container that was not running.
- **45 skills on disk** (`bots/*/skills/*/SKILL.md`, 43 bot + 2 fleet): 35 named
  in their owner's Skills table, 2 fleet skills under `bots/_fleet/skills`
  (`sovthpaw-voice`, `wifi-scanner-control`), and **8** reachable by path but
  named in no published skill list — `ai-daw/stem-separation`,
  `anser/faq-distill`, `turbofit/benchmark-rung`, `turbofit/peer-discovery`,
  `ssi/appeal-packet`, `resume/interview-prep`, `youtube/broll-library`,
  `kart-racer/item-system` — because only the owner edits its BOT.md. The
  validator counts them rather than hiding them.
- **26 open queue rows** across eleven queue files (ten bots + fleet), unchanged
  this run: no row closed, none filed. In three classes: **13 operator-gated**
  (`ssi:private-profile`, `ssi`'s own documents/program row,
  `youtube:long-session-parts`, `pocketshop:amazon-path`, `pocketshop:ev-source`,
  `pocketshop:sale-watch` — needs an order to exist, `anser:corpus-refresh` and
  `anser`'s channel row, `resume`'s client facts, `ai-daw`'s GPU host and
  `ai-daw:second-engine` behind it, `hermes:surface-attach`, `turbofit`'s Darwin
  decision); **6 owner edits in another bot's lane or another repo**
  (`hermes:needs-vs-record`, `skills-declare-orphans` — 8 skills,
  `kart-racer:needs-decision`, `kart-racer:item-definition-gap`,
  `turbofit:pin-drift`, `turbofit:release-gate`'s tag hook); **7 arming rows**
  (`turbofit:artifact-audit-arm`, `kart-racer:roster-sync-arm`,
  `ai-daw:engine-watch-arm`, `ssi:deadline-watch-arm` and `ssi`'s
  `deadline-watch`, `resume:metrics-sweep-arm`, `youtube:weekly-cut`, which is
  also blocked on material — there is no `/opt/data/media/` on this box at all).
  This loop arms nothing, spends nothing, and sends nothing external.
- **Nothing was claimable this run, and the reason is a class, not a sentence:**
  each of the 26 rows resolves to a hand this loop does not have — an operator
  answer, a device, a credential, an order, source material, another bot's
  `BOT.md`, a repo outside this one, or a `cronjob_manage` arm. Re-probed today
  rather than inherited: `command -v xurl` still finds no CLI, `/opt/data/private/`
  still absent and `/opt/data/.hermes/private/` still holds only `resume`, and
  `bots/ssi/.system/` still has no `cases/`. They are grouped by who can act in
  `bots/_fleet/owner-worklist.md`, regenerated today with the literal edit for
  each owner row.
- **Publish is fresh in both roots.** A fresh render (`tools/publish_skills.py .`
  into a scratch home) byte-diffed today against `/opt/data/skills/bots` and
  `/opt/data/.hermes/skills/bots`: identical in both, except an owner-added
  `references/` directory under `pocketshop` in the first root. No republish owed.
- **Gates green at this commit:** `verify_bots.py` 10 bots / 45 skills / 14 loops
  / 0 problems, `senter_agent . --json` parses (105 documents, 106 proposals),
  `pytest` 264 passed / 5 skipped in 131 s, privacy gate PASS on the staged set. The
  bot-wiki log line carries the same counts.
- **`origin/main` is in sync at arrival, and this run's own push was refused.** After
  the 12-18 push landed, `git rev-list --count origin/main..HEAD` and
  `HEAD..origin/main` both read **0** on 12-20 before this run's own edit; the
  eleven-commit backlog recorded on 12-17 is gone. This run's commit
  was attempted and **blocked by the approval policy on the command
  itself** ("writes to a remote repository … cron jobs run without a user
  present"), which forbids retrying by another route — so exactly one commit
  waits for the operator and `origin/main` is one behind until it lands.

| Bot | Callsign | Topic | Status | Live loops | Blocked on |
|---|---|---|---|---|---|
| [[bots/bot-wiki/BOT\|bot-wiki]] | Klerik | the method itself | live | 1 | approve arming turbofit's `artifact-audit` at Monday 07:00 — the last step before TurboSouth can be `live` |
| [[bots/hermes/BOT\|hermes]] | Mesh | one Hermes across devices | live | 1 | its stated Needs — which devices are on the tailnet, phone OS, whether the MacBook keeps a local TurboFit node — are all answered in `devices/_mesh.md` (phone is `pixel-fold` on GrapheneOS, MacBook is a signed-in node), so this row is owed a rewrite (`hermes:needs-vs-record`); the live fault is device-side: `omarchy`'s TurboFit units are `inactive` (`Result=success`, stopped 12-16 17:46) and `:9443/v1/models` answers **502**, while its Hermes 1.0.8 answers `/api/status` `degraded` |
| [[bots/turbofit/BOT\|turbofit]] | TurboSouth | TurboFit local inference + fit matrix | seeding | 0 | Darwin 125.3 GiB download decision; Arete on the unified ladder; an 8 GB card for the smoke test — repo `main` HEAD `50a81f49` (12-08) repointed 14 dead pins and audits 86/86 healthy, but carries no `stale` flag on the 3 re-uploaded sets |
| [[bots/pocketshop/BOT\|pocketshop]] | Binder | MTG card flipping | seeding | 0 | printer IP; eBay token; fee + restock limits; an EV source — MTGStocks publishes box prices, not box EV |
| [[bots/youtube/BOT\|youtube]] | Cutroom | Discord rants → YouTube | seeding | 0 | OBS output path (the ingest now takes any directory, and there is no `/opt/data/media/` here yet, so this gates the arm and one input, not the work); a 30-minute sample; channel identity |
| [[bots/ai-daw/BOT\|ai-daw]] | Riff | music generation plugin | seeding | 0 | GPU host for ACE-Step; plugin vs existing DAW UI |
| [[bots/anser/BOT\|anser]] | Anser | mod answer bot | seeding | 0 | X read credentials (`xurl` absent, re-probed 2026-12-20); channel list + mention policy |
| [[bots/kart-racer/BOT\|kart-racer]] | Apex | **Nous Racers** — Unity kart racer | seeding | 0 | repo visibility; Unity version; a controller to tune deadzones — and a compile gap the record does not name: `ItemBox.cs` returns `ItemDefinition`, which no file defines (tree re-read 2026-12-20: 13 files at `e8bb05a3` (11-16), still no `ItemDefinition.cs`, no `Assets/Scenes/`) |
| [[bots/ssi/BOT\|ssi]] | Beacon | benefits paperwork (two-layer: public template + private profile) | blocked | 0 | private profile not yet created (43 days); documents in hand; any active denial — `appeal-packet` no longer waits on the first one |
| [[bots/resume/BOT\|resume]] | Folio | one client's résumé: ledger, rewrite, tailoring | seeding | 0 | profile shape unconfirmed; `metrics-sweep` run by hand 2026-12-14 and only its arm is left; one-page default undecided |

## What is built, not just specified

| Bot | Working artifact | Proof |
|---|---|---|
| bot-wiki | `scripts/verify_bots.py`, `tools/publish_skills.py`, `fleet-reconcile` cron; `bot-archive` for the lifecycle's other end | 10 bot loaders + the shared `sovthpaw-voice` and `wifi-scanner-control` skills; `bot-reconcile`, `bot-authoring`, `bot-promote`, `bot-archive` all written; loaders byte-identical to a fresh render in both roots (12-20) |
| hermes | the web app and the TurboFit gateway served from the **authority** `omarchy` (443 → `127.0.0.1:9119`, 9443 → `8091`, 9444 → `9127`); `macbook-pro` federated as a TurboFit node; 9 bot profiles | `devices/_mesh.md`; `mesh-health` armed 06:30 — re-probed 2026-12-20 over the SOCKS relay: `/` **302**, `/api/status` Hermes **1.0.8+117** `overall: degraded` (`gateway` ok but `draining`, `dashboard` degraded, 1 unhandled error), `:9443/v1/models` **502** because omarchy's three `turbofit-*` user units are `inactive` (`Result=success`); MacBook signed in, `pixel-fold` offline 6 d |
| turbofit | 62 catalog variants + recipes + manifest + matrix; `release-gate` specs campaign coverage; `artifact-audit` run by hand 2026-11-27 | [PR #51](https://github.com/SouthpawIN/turbofit/pull/51), 936 tests pass; the 1,165-cell campaign is the evidence ledger for every `measured` rung; the audit checked all 30 catalog sources into `bots/turbofit/.system/last-audit.md`; repo `main` HEAD `50a81f49` (12-08) is unchanged today and reports 86/86 healthy via `scripts/audit-catalog-sources`, with `references/model-catalog.json` (51,463 bytes, `sha 9b1a0e694c`) still carrying **zero** `stale` flags |
| pocketshop | `restock_math.py` + `trading_gate.py` decision math; `ev_ingest.py` — a dated EV export (JSON or CSV) into `restock_math.Candidate`s, 30-day and band rules in code; `savings-markets` skill | 46 tests in `bots/pocketshop/tests/` (35 + 11 new); [PR #2](https://github.com/SouthpawIN/pocket-shop/pull/2) for the original EV path; `ev_ingest` proven 2026-12-13 on synthetic exports — sorted candidates, byte-identical repeat, and five refusals that write nothing |
| youtube | `scripts/cutroom.py` render + package; `scripts/ingest.py` — the loop's missing ingest (`nightly-ingest` step 1): content-hash dedupe, stream-copy remux, ledger, 40 GiB floor; `skills/broll-library` | 36 tests (27 + 9 ingest); ingest proven 2026-12-18 on synthetic clips — repeat run byte-identical (`ingest_ledger.json` `sha256 799156c5…`), a renamed re-copy counted `already_ingested` not a second session, and five refusals that write nothing (zero-byte 4, text-as-`.mp4` 4, missing dir 3, unreadable ledger 3, under-floor 5), report at `bots/youtube/.system/last-ingest.md`; broll-library proven 2026-12-12 (index and insets byte-identical, four refusals) |
| ai-daw | `plugin/` — six `daw_*` tools, adapters (acestep / replicate / dryrun), renderer; `eval/` — the frozen 6-prompt eval harness `engine-watch` runs | 35 tests (28 plugin + 7 eval), real audio via ffmpeg, no weights; the harness rendered 6/6 on `dryrun` and repeated byte-identically — `bots/ai-daw/.system/last-eval.json`, verdict `unscored - human listen required` until a human scores it |
| anser | `scripts/corpus.py` fetch/cache/cite/refuse | 12 tests, import mode needs no credentials; `faq-distill` skill written 2026-11-11 |
| kart-racer | Unity project at [SouthpawIN/nous-racers](https://github.com/SouthpawIN/nous-racers) (default branch `master`): 7 C# scripts + 35-character roster; `.system/roster.md`; `roster-sync` run by hand 2026-11-29; `skills/item-system` — the `nrcu-items/v1` contract plus `scripts/item_check.py` | 9 roster tests + 19 item-contract tests; `tools/check_project.py` ok but blind to the missing type; `last-roster-sync.md` — 38 upstream profiles vs 35 entries, byte-identical repeat; item-system proven 2026-12-15 on a synthetic 4-item table (`table_sha256 98174d8c…`) with thirteen refusals that write nothing; **not yet compiled** — the `master` tree re-read 2026-12-20 is 13 files at `e8bb05a3` with `Assets/Scripts/Items/ItemBox.cs`, no `ItemDefinition.cs`, no `Assets/Scenes/`, and no Unity editor here |
| ssi | `scripts/casefile.py` intake/deadlines/review/fill; `skills/appeal-packet` (denial sidecar + stdlib planner) | 9 tests on synthetic AcroForm PDFs; appeal-packet proven on six synthetic controls — happy path exit 0 with deadline `notice_date + 60`, byte-identical repeat (`sha256 153785a9…`), and four refusals that write nothing or write an OVERDUE plan and exit 5 |
| resume | `scripts/resume.py` parse/lint/ledger/keywords/render; `skills/interview-prep`; `.system/metrics_sweep.py` — the monthly read-only sweep as code | 13 tests on synthetic résumés; a real master linted to 0 errors and rendered to .docx, read back; interview-prep proven on six synthetic controls (`sha256 617c554419ac…`), three refusals plus an exit 5 honest-gap brief; metrics-sweep run 2026-12-14 — 8 roles / 25 bullets / 30 `[[CONFIRM]]` markers, byte-identical repeat (`sha256 57a98794…`) |

## Known drift

- **Only two jobs can move any of this, and both belong to one bot each.**
  `cron/jobs.json` in `default` holds four jobs and no `profiles/<slug>/cron/`
  holds a single one, so the fleet's autonomous runners are `fleet-reconcile`
  (Klerik) and `mesh-health` (which loads `bot-hermes`); the other two are
  infrastructure watchdogs. Eight bots — `ai-daw`, `anser`, `kart-racer`,
  `pocketshop`, `resume`, `ssi`, `turbofit`, `youtube` — have no scheduled
  session at all, and the ninth (`hermes`) runs only a read-only health loop, so
  not one of the owner rows or the arming rows can drain without the operator
  opening that bot's own session. Klerik's boundary rule ("never edit another
  bot's `BOT.md`") is not the bottleneck; the missing per-bot runner is. The
  claim record: six reconciles claimed nothing (12-01 … 12-08), six then claimed
  in a row — `ssi:appeal-packet` (12-09), `resume:interview-prep` (12-10),
  `youtube:broll-library` (12-12), `pocketshop:ev-discovery` (12-13),
  `resume:metrics-sweep` (12-14), `kart-racer:item-system` (12-15) — then
  12-16 and 12-17 claimed nothing, **12-18 closed `youtube:nightly-ingest`**
  (the ingest existed as no code at all, not a missing credential), and
  **12-20 claimed nothing**: all 26 rows were re-read row by row against what
  their artifact must *assert*, and each one still needs a hand outside this
  loop.
- **A test found what reading did not: the ledger's own counts.** Running
  `metrics-sweep` scored Uber `1/3` quantified — as the ledger's Roles table does
  — but no Uber bullet carries a digit; the only "number" in that role is the
  word `Platinum`. One line for the owner, and a reminder that a table's counts
  are a claim like any other.
- **The clones diverge one commit at a time, and the stray outside `bots/` is
  still there.** Both clones (`~/work/agent-wiki`, `~/.hermes/wiki`) hold the
  same `bots/*/.system/` trees; `~/work/agent-wiki` is behind on the tracked
  history, so a reconcile must read `.system/` from this clone and never conclude
  a bot is idle from the other. One untracked path remains and is *not* this
  loop's to move: `topics/turbofit/catalog-configuration-checklist.md` (a
  turbofit benchmark campaign page, dated November) sits outside `bots/`, so the
  git contract leaves it alone — noted, not deleted and not committed.
- **`ssi` is 43 days `blocked`** (seeded 2026-11-07) with no human reply, so the
  14-day demote-to-`paused` rule is long overdue. The row is Beacon's BOT.md,
  which only its owner edits, so the demotion stays a one-line owner edit;
  `bot-archive` carries the exact four lines it touches and the unpause ask, so
  the pause and the ask cannot drift apart. Said once, not nightly.
- **`hermes` moved its authority and not its Needs.** The record says `omarchy`
  is the authority (`https://omarchy.tail6ff78b.ts.net/`, gateway `:9443` → 8091,
  `hermes-vps` retired and offline), yet the BOT.md `## Needs from the operator`
  still asks which devices are on the tailnet, which phone OS, and whether the
  MacBook keeps a local TurboFit node role — all three answered in
  `devices/_mesh.md` (the MacBook *is* a signed-in node; the phone is
  `pixel-fold`, signed in 2026-12-01, now offline 6 d). What is actually down is
  `omarchy`'s TurboFit stack, `inactive` since 12-16 17:46:26 (`:9443/v1/models`
  **502**, re-measured 12-20), and restarting it is a device-side action. Filed
  as `hermes:needs-vs-record`; owner edit. The 19-day `443 → 127.0.0.1:8788`
  finding is **moot, not fixed** — the box it was recorded on is retired.
- **`kart-racer` index truth is behind its repos.** The game repo was renamed
  `SouthpawIN/nrcu-kart` → `SouthpawIN/nous-racers` while its BOT.md `repos:`
  frontmatter still says `nrcu-kart`, and its Needs still asks for a Unity
  version that `ProjectSettings/ProjectVersion.txt` already fixes at
  `6000.0.32f1`. The roster is stale in one visible place (`turbo-fit` display
  still `Turbo Fit / Sovthpaw`; upstream made **Sovthpaw** primary on
  `2026-11-17`), **0 of 35 portrait files exist in the repo**, and the tree read
  on 2026-12-20 is still 13 files at `e8bb05a3` with no `Assets/Scenes/` — so
  there is no cup to hang items on yet. Owner edits, staged in
  `.system/last-roster-sync.md`.
- **`pocketshop`'s EV loop was blocked on a fiction.** `ev-discovery` step 1 says
  "refresh MTGStocks EV", and MTGStocks publishes no EV: the sealed index is
  1,003,259 bytes of JSON for 320 sets and carries `latestPrice.average/market`
  only, with `contains: []` on the product detail and CloudFront 403s once
  unattended polling starts (probed 2026-12-13). The band is not empty (121
  priced "Booster Box" products, 20 inside $150–$250), so the loop waits on a
  *field*: the source is `pocketshop:ev-source` (the operator's call), the
  ingest is `bots/pocketshop/ev_ingest.py` (built, 11 tests), and the loop stays
  `ready` with its MTGStocks wording — Binder's line to change.
- **Undeclared skills** — `ai-daw/stem-separation`, `anser/faq-distill`,
  `turbofit/benchmark-rung`, `turbofit/peer-discovery`, `ssi/appeal-packet`,
  `resume/interview-prep`, `youtube/broll-library`, `kart-racer/item-system`:
  the procedure exists and is unreachable from the bot that owns it. One line per
  owner fixes it — TurboSouth has already proven that twice (`support-verify`,
  `peer-discovery`), Binder once (`savings-markets`).
- **`kart-racer` cannot compile, and its own structural check says it is fine.**
  `ItemBox.cs:13` declares `public ItemDefinition[] table;` and `Take()` returns
  `ItemDefinition`, but `Assets/Scripts/Items/` holds only `ItemBox.cs` — no
  `ItemDefinition.cs` anywhere in the tree (re-read 2026-12-20).
  `tools/check_project.py` requires `ItemBox.cs` and not the type it exposes, so
  it prints `ok` on a project whose first compile ends at a missing class. The
  contract is written (`skills/item-system`, `nrcu-items/v1`, 19 tests) so the
  data can be authored and gated before an editor exists; the C# asset is Apex's,
  filed as `kart-racer:item-definition-gap`.
- **Publish is two roots.** `tools/publish_skills.py` defaults to
  `$HERMES_HOME/skills` (`/opt/data/skills` under cron); a session started with
  the default home reads `~/.hermes/skills`. Render into both, then byte-diff a
  fresh render against each — mtimes across roots prove nothing (done 12-20:
  both byte-identical modulo pocketshop's owner-added `references/`). A loader
  renders mission and Needs but not `## Log`, so a log-only edit owes no
  republish. Note what the publisher does **not** do: it renders one skill per
  bot from `BOT.md`, so a new `bots/<slug>/skills/*/SKILL.md` is installed only
  after its owner declares it — `youtube/broll-library` is on disk, unlisted,
  and therefore unpublished by design.
- **`.system/` is gitignored and per-clone.** Queues, `continuity.md`,
  `injections.md` and the hand-run reports (`last-ingest.md`, `last-audit.md`,
  `last-metrics-sweep.md`) exist only in the clone that holds them; a fresh
  clone starts with no queue and every run there claims nothing. Both clones
  were also corrupted together once by an interrupted fetch (0-byte loose
  objects, HEAD unreadable); the repair is delete-only-0-byte-objects,
  `git fetch`, then rebuild the tree from `origin/main`, never `reset --hard`.
- **Private-profile pattern.** Where a bot needs household/account/device facts,
  the repo carries only the shape and the loader contract; the values live at
  `$HERMES_PRIVATE/<bot>/` and are never committed. `ssi` is the reference
  implementation (`bots/ssi/.system/profiles/README.md`); `pocketshop` applies it
  to seller identity and tokens, `hermes` to device names, `resume` to the
  client's whole history.
- **`pocketshop` ↔ `ssi` flatbed arbitration** is one table in
  `bots/_fleet/skills/wifi-scanner-control` (07:00–19:00 cards, 19:00–07:00
  documents, `deadline-watch` outranks both), published to
  `$HERMES_HOME/skills/fleet/wifi-scanner-control/`.

## Cross-bot dependencies

- `hermes` (Mesh) must land before `anser` and `ssi` are pleasant: both want to
  be reachable from the phone. That is one device — `pixel-fold`, signed in
  2026-12-01, offline **6 d** on 2026-12-20 (`pixel-fold-1` is listed and up).
- `pocketshop` and `ssi` share one physical asset: the Wi-Fi printer/scanner.
  `pocketshop` gets it for card flatbeds, `ssi` for documents. Neither may
  reconfigure it without telling the other (queue item in both). The runtime
  contract between them is `bots/_fleet/skills/wifi-scanner-control`.
- `turbofit` computes the local hardware budget that `ai-daw` and `youtube` want
  for local inference. TurboSouth publishes the matrix; the other two read it.
  `omarchy` (2× RTX 3090) is the host — `:8091/v1/models` answered **200** on
  12-16, but its `turbofit-*` units have been `inactive` since 12-16 17:46 and
  `:9443/v1/models` answers **502** (re-measured 12-20) until they are
  restarted; `christophers-macbook-pro` is signed in but is not serving a
  gateway — which answers Riff's "where does the GPU live" in practice (the
  3090 box), and the row still wants it written down.
- `resume` feeds nothing and is fed by nothing: one client, one private profile,
  two skills that read the ledger (`role-tailor`, `interview-prep`) and one
  read-only sweep (`metrics-sweep`). Its only cross-bot surface is the
  `[[CONFIRM]]` list, which is the client's, not a bot's.

## Standing rules

- Public output says **sovthpaw**, never the operator, never Southpaw.
- Nothing spends money without a hold point satisfied.
- Every bot's `## Log` is append-only and newest-first.
- A queue row whose reason is "arm after X exists" is blocked on *work*, not on
  arming: build X, run it by hand, write the artifact, and leave only the
  `cronjob_manage` half for the operator. Read the reason, not the class.
