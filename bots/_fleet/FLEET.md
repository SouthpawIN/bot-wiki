---
type: index
title: Fleet
updated: 2026-12-13
tags: [fleet, index]
---

# Fleet

Ten bots: nine per topic, plus `bot-wiki` (Klerik), which maintains the method
they all run on. Status legend: `live` (running now), `seeding` (skills written,
loops not yet armed), `blocked` (needs a human decision), `paused` (archived —
kept, not deleted).

Verified against every `bots/*/BOT.md` on 2026-12-13, mechanically; status and
live-loop count are read from each BOT.md's frontmatter and its own Loops table,
and **Blocked on** compresses that bot's `## Needs from the operator`, never
invents one. Ten rows against ten BOT.md files, all ten agree: 2 `live` at 1 loop
each, 7 `seeding` at 0, `ssi` `blocked` at 0. Two cells carry facts re-probed
today rather than copied: `omarchy` answers `200` on `:9443/v1/models` while the
MacBook is `idle, tx 768 rx 172` on the tailnet and answers **`000`** on `:8091`
— day 12 of a reachable host with a down gateway, which is a restart, not a
wake; and `ssi` is 36 days blocked. A third cell moved by measurement rather
than by waiting: `pocketshop`'s EV source was tested, not inherited, and the
loop's premise changed with the test (see the EV bullet under Known drift).

Bookkeeping, counted not estimated:

- **14 loops declared, 14 on disk** — 2 `live`, 2 `ready`, 10 `spec`, none
  orphaned. Both `live` loops are backed by enabled cron jobs, not just declared
  state: `fleet-reconcile` at `0 6 * * *` and `mesh-health` at `30 6 * * *`,
  both with this wiki as workdir. Four jobs exist in `default`
  (`/opt/data/cron/jobs.json`): those two loops plus `turbofit-gateway-watchdog`
  (every 10m) and `model-archive-watch` (every 30m), which are not bot loops. No
  `profiles/<slug>/cron/` holds a job definition, so the fleet still has exactly
  two autonomous runners. A loop whose BOT.md says `live` with no job behind it
  is an index bug.
- **The heartbeat held this run.** `fleet-reconcile`'s stamps read
  `last_run_at 2026-12-12T15:58` (`ok`) with `next_run_at 2026-12-13T06:00`
  consumed at 06:00 — this run *is* that dispatch, 13 h after yesterday's 15:58
  catch-up and the first on-time fire since 2026-12-10. `mesh-health` last ran
  12-12T15:52 (`ok`) and is due 06:30 today. The standing pattern is the risk
  rather than the memory: 12-04, 12-06, 12-09, 12-10, 12-11 and 12-12 all landed
  between 08:00 and 23:45 on a 06:00 schedule, 12-05 and 12-07 never ran, 12-08
  died `interrupted` at 21:49, and 12-11 ended `error` — a lost day costs the
  same as a sleeping box does.
- **44 skills on disk** (`bots/*/skills/*/SKILL.md`, 42 bot + 2 fleet): 35 named
  in their owner's Skills table, 2 fleet skills under `bots/_fleet/skills`
  (`sovthpaw-voice`, `wifi-scanner-control`), and **7** reachable by path but
  named in no published skill list — `ai-daw/stem-separation`,
  `anser/faq-distill`, `turbofit/benchmark-rung`, `turbofit/peer-discovery`,
  `ssi/appeal-packet`, `resume/interview-prep`, and `youtube/broll-library`
  (written 2026-12-12) — because only the owner edits its BOT.md. The validator
  counts them rather than hiding them.
- **27 open queue rows** across eleven queue files (ten bots + fleet) — the same
  count as 2026-12-12 for a reason worth stating: `pocketshop:ev-discovery`
  closed and `pocketshop:ev-source` opened in its place, so the queue shrank by
  nothing and got sharper. In four classes: **16 operator-gated** (a credential,
  device, order, material, price assumption or decision — `ssi:private-profile`,
  `ssi`'s document row, `hermes:surface-attach`, `pocketshop:amazon-path`,
  `pocketshop:ev-source`, `sale-watch`, `anser:corpus-refresh`, `anser` channels,
  `resume` client facts, `metrics-sweep`'s approval, `youtube:nightly-ingest`,
  the operator-deferred `youtube:long-session-parts` and `weekly-cut`, the
  Darwin decision, Arete and the 8 GB card, `ai-daw`'s GPU host and
  `ai-daw:second-engine` behind it); **5 owner edits inside another bot's lane**
  (`hermes:needs-vs-record`, `skills-declare-orphans` — now 7 skills,
  `kart-racer:needs-decision`, `turbofit:pin-drift`, `turbofit:release-gate`'s
  tag hook); **4 arming rows** (`turbofit:artifact-audit-arm`,
  `kart-racer:roster-sync-arm`, `ai-daw:engine-watch-arm`,
  `ssi:deadline-watch-arm`); **2 waiting on a first artifact** (a playable cup, a
  first deadline row). This loop arms nothing, spends nothing, and sends nothing
  external. The blocker *tested* today rather than inherited is the EV one, and
  the test reversed it: MTGStocks answers its sealed index unauthenticated
  (`200`, 1,003,259 bytes, 320 sets, 1993–2027) and carries **no EV field at
  all** — so the row is now blocked on a missing field, not on a bot wall, and
  the wall was never the reason.
- **The open rows are one page:** `bots/_fleet/owner-worklist.md` groups them by
  who can act and writes out the literal edit for each owner row. It is derived
  from the queues and regenerated each reconcile; the queues stay authoritative.
- **Gates green at this commit:** `verify_bots.py` 10 bots / 44 skills / 14 loops
  / 0 problems, `senter_agent . --json` parses (104 documents), `pytest` 236
  passed / 5 skipped (11 of them the new `ev_ingest` tests), privacy gate PASS on
  the staged set. The bot-wiki log line carries the same counts.

| Bot | Callsign | Topic | Status | Live loops | Blocked on |
|---|---|---|---|---|---|
| [[bots/bot-wiki/BOT\|bot-wiki]] | Klerik | the method itself | live | 1 | approve arming turbofit's `artifact-audit` at Monday 07:00 — the last step before TurboSouth can be `live` |
| [[bots/hermes/BOT\|hermes]] | Mesh | one Hermes across devices | live | 1 | its own `## Needs` rewrite — the record now answers all three asks (phone `pixel-fold` on GrapheneOS, **signed in 2026-12-01**; MacBook keeps its node role); the live fault is device-side: on 2026-12-13 the MacBook reads `idle, tx 768 rx 172` on the tailnet while `:8091` answers `000`, so its gateway needs a restart — day 12, see drift |
| [[bots/turbofit/BOT\|turbofit]] | TurboSouth | TurboFit local inference + fit matrix | seeding | 0 | Darwin 125.3 GiB download decision; Arete on the unified ladder; an 8 GB card for the smoke test |
| [[bots/pocketshop/BOT\|pocketshop]] | Binder | MTG card flipping | seeding | 0 | printer IP; eBay token; fee + restock limits; an EV source — MTGStocks publishes box prices, not box EV |
| [[bots/youtube/BOT\|youtube]] | Cutroom | Discord rants → YouTube | seeding | 0 | OBS output path; a 30-minute sample; channel identity |
| [[bots/ai-daw/BOT\|ai-daw]] | Riff | music generation plugin | seeding | 0 | GPU host for ACE-Step; plugin vs existing DAW UI |
| [[bots/anser/BOT\|anser]] | Anser | mod answer bot | seeding | 0 | X read credentials; channel list + mention policy |
| [[bots/kart-racer/BOT\|kart-racer]] | Apex | **Nous Racers** — Unity kart racer | seeding | 0 | repo visibility; Unity version; a controller to tune deadzones |
| [[bots/ssi/BOT\|ssi]] | Beacon | benefits paperwork (two-layer: public template + private profile) | blocked | 0 | private profile not yet created (36 days); documents in hand; any active denial — `appeal-packet` no longer waits on the first one |
| [[bots/resume/BOT\|resume]] | Folio | one client's résumé: ledger, rewrite, tailoring | seeding | 0 | profile shape unconfirmed; `metrics-sweep` unarmed; one-page default undecided |

## What is built, not just specified

| Bot | Working artifact | Proof |
|---|---|---|
| bot-wiki | `scripts/verify_bots.py`, `tools/publish_skills.py`, `fleet-reconcile` cron; `bot-archive` for the lifecycle's other end | 10 bot loaders + the shared `sovthpaw-voice` and `wifi-scanner-control` skills; `bot-reconcile`, `bot-authoring`, `bot-promote`, `bot-archive` all written |
| hermes | the web app and the TurboFit gateway served from the **authority** `omarchy` (443 → `127.0.0.1:9119`, 9443 → `8091`, 9444 → `9127`); `macbook-pro` federated as a TurboFit node; 9 bot profiles | `devices/_mesh.md` re-verified 2026-12-02 — `/api/status` version 0.23.6, gateway running, overall ok; re-probed 2026-12-12 — omarchy `:9443/v1/models` **200** with 13 local models and **no `100.81.37.77/...` peer row** (the stale route is gone), authority now on **1.0.2** per mesh-health's 15:52 entry, while the MacBook host is `active` and answers `000` on `:8091`, `:9119` and its ts.net name — `mesh-health` armed 06:30 |
| turbofit | 62 catalog variants + recipes + manifest + matrix; `release-gate` specs campaign coverage; `artifact-audit` run by hand 2026-11-27 | [PR #51](https://github.com/SouthpawIN/turbofit/pull/51), 936 tests pass; the 1,165-cell campaign is the evidence ledger for every `measured` rung; the audit checked all 30 catalog sources against HF HEAD (5 pins behind, 3 re-uploads, 5 new files) into `bots/turbofit/.system/last-audit.md` |
| pocketshop | `restock_math.py` + `trading_gate.py` decision math; `ev_ingest.py` — a dated EV export (JSON or CSV) into `restock_math.Candidate`s, 30-day and band rules in code; `savings-markets` skill | 46 tests in `bots/pocketshop/tests/` (35 + 11 new); [PR #2](https://github.com/SouthpawIN/pocket-shop/pull/2) for the original EV path; `ev_ingest` proven 2026-12-13 on synthetic exports — sorted candidates, byte-identical repeat, and five refusals (exit 3 missing file / 4 undated, future-dated, non-numeric or within-file duplicate / 5 under three candidates) that write nothing |
| youtube | `scripts/cutroom.py` render + package; `skills/broll-library` (index a b-roll tree, place insets by rule) | 27 tests on synthetic media; broll-library proven 2026-12-12 on 7 generated controls — index byte-identical (`sha256 6fb02b90…`), 3/3 segments placed from 4 clips with no reuse, `insets.json` byte-identical (`sha256 d9b48981…`), and four refusals (2 no video / 3 unreadable clip / 4 malformed segments / 5 no honest match) that write nothing |
| ai-daw | `plugin/` — six `daw_*` tools, adapters (acestep / replicate / dryrun), renderer; `eval/` — the frozen 6-prompt eval harness `engine-watch` runs | 35 tests (28 plugin + 7 eval), real audio via ffmpeg, no weights; the harness run rendered 6/6 on `dryrun` and repeated byte-identically — `bots/ai-daw/.system/last-eval.json`, verdict `unscored - human listen required` until a human scores it |
| anser | `scripts/corpus.py` fetch/cache/cite/refuse | 12 tests, import mode needs no credentials; `faq-distill` skill written 2026-11-11 |
| kart-racer | Unity project at [SouthpawIN/nous-racers](https://github.com/SouthpawIN/nous-racers) (renamed from `nrcu-kart`): 7 C# scripts + 35-character roster; `.system/roster.md` — the source audit, 71 `[[UNSOURCED]]` markers, 12 needs-decision items; `roster-sync` run by hand 2026-11-29 | 9 roster tests; `tools/check_project.py` ok; `bots/kart-racer/.system/last-roster-sync.md` — 38 upstream profiles vs 35 entries, byte-identical repeat, errors on a bogus repo; **not yet compiled** — needs a Unity editor |
| ssi | `scripts/casefile.py` intake/deadlines/review/fill; `skills/appeal-packet` (denial sidecar + stdlib planner) | 9 tests on synthetic AcroForm PDFs; appeal-packet proven on six synthetic controls — happy path exit 0 with deadline `notice_date + 60`, byte-identical repeat (`sha256 153785a9…`), and four refusals that write nothing (3 / 4 / 2) or write an OVERDUE plan and exit 5 |
| resume | `scripts/resume.py` parse/lint/ledger/keywords/render; `skills/interview-prep` (posting + ledger → interview brief, stdlib planner) | 13 tests on synthetic résumés; a real master linted to 0 errors and rendered to .docx, read back; interview-prep proven on six synthetic controls — exit 0 `sha256 617c554419ac…`, byte-identical repeat, and three refusals (2 / 3 / 4) plus an exit 5 honest-gap brief |

## Known drift

- **Only two jobs can move any of this, and both belong to one bot each.**
  `cron/jobs.json` in `default` holds four jobs and no `profiles/<slug>/cron/`
  holds a single one, so the fleet's autonomous runners are `fleet-reconcile`
  (Klerik) and `mesh-health` (which loads `bot-hermes`); the other two are
  infrastructure watchdogs. Eight bots — `ai-daw`, `anser`, `kart-racer`,
  `pocketshop`, `resume`, `ssi`, `turbofit`, `youtube` — have no scheduled
  session at all, and the ninth (`hermes`) runs only a read-only health loop, so
  not one of the five rows filed in another bot's lane or the four arming rows can
  drain without the operator opening that bot's own session. Klerik's boundary
  rule ("never edit another bot's `BOT.md`") is not the bottleneck; the missing
  per-bot runner is.
  Six consecutive reconciles (2026-12-01 … 12-08) claimed nothing. Four runs
  have now claimed in a row — `ssi:appeal-packet` (12-09),
  `resume:interview-prep` (12-10), `youtube:broll-library` (12-12) and
  `pocketshop:ev-discovery` (12-13) — and the first three were claimable for one
  reason: the artifact was a `SKILL.md` this loop may write, not another bot's
  `BOT.md`. The fourth was claimable for a different one and is the pattern worth
  keeping: its blocker had a **date on it**, the date was tested, and the test
  replaced the blocker — "MTGStocks is a bot wall" became "MTGStocks publishes no
  EV field", which is a different row and a different owner. The remaining 27
  rows have no executor.
- **`origin/main` is six commits behind this clone, and the one-way check is the
  only one that sees it.** GitHub still serves `d01a06fd` (the 2026-12-06
  reconcile) while local HEAD holds six commits on top: 12-09 reconcile,
  mesh-health 12-10, the 12-10 reconcile, mesh-health 12-12, the 12-12 reconcile
  (`e9b14ceb`) and this run. Each run that checks only `git log HEAD..origin/main`
  reads "current" and is wrong, because that command asks whether *origin* is
  ahead; the count that matters is `git rev-list --count origin/main..HEAD` = 6.
  A scheduled run may not write to a remote branch (the approval policy refuses
  `git push` with no user present), so the local-only window grows by one commit
  per run until the operator pushes; the remote is the stale copy, not the sync
  point, and the 12-11 run left no commit at all because it ended `error`.
- **Both clones arrived clean this run, for the first time in a week.**
  `~/.hermes/wiki` and `~/work/agent-wiki` were both at `e9b14ceb` with an empty
  `git status`, so nothing had to be repaired, rebased or merged and no other
  bot's file was in flight. Yesterday's overlap is closed: mesh-health's
  2026-12-11 entry and its 15:52 12-12 catch-up landed as `e8cfd5c9`, and that
  entry's open question — "MacBook `:8091` gateway untested this run" — was
  answered by yesterday's probe and again today (`000`, host `idle`). One stray
  remains untracked in the live clone and is *not* this loop's to move:
  `topics/turbofit/catalog-configuration-checklist.md` (a turbofit benchmark
  campaign page, dated November) sits outside `bots/`, so the git contract leaves
  it alone; noted, not deleted and not committed.
- **`ssi` is 36 days `blocked`** (seeded 2026-11-07) with no human reply, so the
  14-day demote-to-`paused` rule is overdue. The row is Beacon's BOT.md, which
  only its owner edits, so the demotion stays a one-line owner edit;
  `bot-archive` carries the exact four lines it touches and the unpause ask, so
  the pause and the ask cannot drift apart. Said once, not nightly.
- **`hermes` moved its authority and not its Needs.** Since 2026-11-29 the
  record says `omarchy` is the authority (`https://omarchy.tail6ff78b.ts.net/`,
  gateway `:9443` → 8091, `hermes-vps` retired and offline), yet the BOT.md
  `## Needs from the operator` still asks which devices are on the tailnet, which
  phone OS, and whether the MacBook keeps a local TurboFit node role — all three
  answered in `devices/_mesh.md` (the MacBook *is* a node; on 2026-12-03, 12-04,
  12-06, 12-09 and 12-10 its gateway accepted nothing, on 12-11 the host was
  offline, and on **2026-12-13 the host reads `idle, tx 768 rx 172` while
  `:8091` still answers `000`** — day 12 of a device-side restart it has not been
  given, and omarchy has already stopped advertising the
  `100.81.37.77/cyber-tiel-coder-35b-a3b` route; the phone is
  `pixel-fold`/GrapheneOS, **signed in 2026-12-01**, with dashboard
  sign-in on the device still unverified and its tailnet row now reasonless
  `-`). Filed as `hermes:needs-vs-record`; owner edit. The 19-day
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
- **`pocketshop`'s EV loop was blocked on a fiction.** `ev-discovery` step 1 says
  "refresh MTGStocks EV", and MTGStocks publishes no EV: the sealed index is
  1,003,259 bytes of JSON for 320 sets and carries `latestPrice.average/market`
  only, with `contains: []` on the product detail and CloudFront 403s once
  unattended polling starts (probed 2026-12-13). The old "bot wall" note reached
  the right verdict for the wrong reason — the site renders fine in a browser.
  What the index does prove is that the band is not empty: **121** priced
  "Booster Box" products, **20** inside $150–$250. So the loop waits on a
  *field*, not on traffic: the source is now `pocketshop:ev-source` (the
  operator's call), the ingest is `bots/pocketshop/ev_ingest.py` (built, 11
  tests), and the loop itself is untouched at `ready` — its step 1 still names
  MTGStocks and that wording is Binder's line to change.
- **Undeclared skills** (`ai-daw/stem-separation`, `anser/faq-distill`,
  `turbofit/benchmark-rung`, `turbofit/peer-discovery`, `ssi/appeal-packet`,
  `resume/interview-prep`, `youtube/broll-library`): the procedure exists and
  is unreachable from the bot that owns it. One line per owner fixes it —
  TurboSouth has already proven that twice (`support-verify`, `peer-discovery`),
  Binder once (`savings-markets`).
- **Publish is two roots.** `tools/publish_skills.py` defaults to
  `$HERMES_HOME/skills` (`/opt/data/skills` under cron); a session started with
  the default home reads `~/.hermes/skills`. Render into both, then byte-diff a
  fresh render against each — mtimes across roots prove nothing. A loader
  renders mission and Needs but not `## Log`, so a log-only edit owes no
  republish. A published skill older than its BOT.md is drift; one that is
  missing is a bot that does not exist from a session's side. Note what the
  publisher does **not** do: it renders one skill per bot from `BOT.md`, so a new
  `bots/<slug>/skills/*/SKILL.md` is installed only after its owner declares it —
  `youtube/broll-library` is on disk, unlisted, and therefore unpublished by
  design.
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
  `omarchy` (2× RTX 3090) is serving; `macbook-pro` is **not** — on 2026-12-12 the
  host is awake and every port refuses — which answers Riff's "where does the GPU
  live" in practice, and the row still wants it written down.
- `resume` feeds nothing and is fed by nothing: one client, one private profile,
  two skills that read the ledger (`role-tailor`, `interview-prep`). Its only
  cross-bot surface is the `[[CONFIRM]]` list, which is the client's, not a bot's.

## Standing rules

- Public output says **sovthpaw**, never the operator, never Southpaw.
- Nothing spends money without a hold point satisfied.
- Every bot's `## Log` is append-only and newest-first.
- A queue row whose reason is "arm after X exists" is blocked on *work*, not on
  arming: build X, run it by hand, write the artifact, and leave only the
  `cronjob_manage` half for the operator. Read the reason, not the class.
