---
type: index
title: Fleet
updated: 2026-12-17
tags: [fleet, index]
---

# Fleet

Ten bots: nine per topic, plus `bot-wiki` (Klerik), which maintains the method
they all run on. Status legend: `live` (running now), `seeding` (skills written,
loops not yet armed), `blocked` (needs a human decision), `paused` (archived —
kept, not deleted).

Verified against every `bots/*/BOT.md` on 2026-12-17, mechanically; status and
live-loop count are read from each BOT.md's frontmatter and its own Loops table,
and **Blocked on** compresses that bot's `## Needs from the operator`, never
invents one. Ten rows against ten BOT.md files, all ten agree: 2 `live` at 1 loop
each, 7 `seeding` at 0, `ssi` `blocked` at 0. No bot's status or frontmatter
moved since 2026-12-16; the one BOT.md that changed is `hermes`, which took a
`## Log` line only, and a log-only edit changes no loader.

**The mesh reading of 12-16 is superseded, and the correction is the point.**
`omarchy`'s TurboFit stack — `turbofit-gateway`, `turbofit-controller`,
`turbofit-strata` — stopped **cleanly at 2026-12-16 17:46:26** (`Result=success`,
`ExecMainStatus=0`, "campaign-safe API continuity"), so `:9443/v1/models` answers
**502** today where it answered **200** on 12-16, and the MacBook is **signed in**
(Nous token refreshes from `100.81.37.77` at 08:23–08:25). That retires the
"MacBook gateway dead, day 15" line: the MacBook's sign-in was never the fault,
and what is down today is the authority's inference stack, awaiting a
device-side restart. The authority itself is up on **1.0.5** but reports
`overall: degraded` (dashboard component, 1 unhandled error at 08:28:01,
`selftest: unknown`). Those are `mesh-health`'s 08:29 measurements, not this
run's: this run's own HTTP probes could not be made at all — the container's
SOCKS relay on `:1055` was not listening — so no `000` in this file is an
observation made today.

Other cells were re-probed, not copied: `ssi` is **40 days** blocked (seeded
2026-11-07) with no `cases/` directory at all; `anser`'s credential row is still
a real gap — `command -v xurl` finds no CLI, `/opt/data/.hermes/private/` holds
only `resume` and `/opt/data/private/` does not exist; `nous-racers` `master` is
still 19 paths with `Assets/Scripts/Items/ItemBox.cs` and no
`ItemDefinition.cs`; and `turbofit`'s `references/model-catalog.json` at remote
HEAD `50a81f49` (2026-12-08) carries **zero** `stale` occurrences. That HEAD is
itself new to this index — it was `268b113` on 12-16 — and its message is an
audit, not a fix: *fourteen entries could not be downloaded at all, 72 of 86
healthy*, with a new `scripts/audit-catalog-sources`. The tailnet roster today:
`hermes-vps` offline (retired), `chriss-s10` offline 37 d, `pixel-fold` offline
3 d, `surface-duo-2` offline 1 d, `pixel-fold-1` listed with no reason,
`omarchy` and `christophers-macbook-pro` **active** (direct, tx 71,500 / rx
84,604 on omarchy).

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
- **Fourth consecutive missed slot, and the two runners now overlap.**
  `fleet-reconcile`'s last recorded dispatch was `2026-12-16T15:34` (`ok`, itself
  a catch-up), and this run started **08:27** — 2 h 27 m after its 06:00 slot,
  the 12-17 slot never fired on time. `mesh-health` ran the same catch-up at
  **08:29**, committed `af5cbb57`, and was still writing while this run read the
  tree. Both jobs' `next_run_at` already pointed at 12-18. 12-14 (23:22), 12-15
  (23:32), 12-16 (15:25 / 15:29) and now 12-17 (08:27) have all been catch-ups;
  12-05, 12-07, 12-08, 12-10, 12-12 and 12-15 never fired at their slot at all,
  12-08 died `interrupted` at 21:49 and 12-11 ended `error`. A lost day costs the
  same as a sleeping box does.
- **45 skills on disk** (`bots/*/skills/*/SKILL.md`, 43 bot + 2 fleet): 35 named
  in their owner's Skills table, 2 fleet skills under `bots/_fleet/skills`
  (`sovthpaw-voice`, `wifi-scanner-control`), and **8** reachable by path but
  named in no published skill list — `ai-daw/stem-separation`,
  `anser/faq-distill`, `turbofit/benchmark-rung`, `turbofit/peer-discovery`,
  `ssi/appeal-packet`, `resume/interview-prep`, `youtube/broll-library`,
  `kart-racer/item-system` — because only the owner edits its BOT.md. The
  validator counts them rather than hiding them.
- **27 open queue rows** across eleven queue files (ten bots + fleet), unchanged
  since 2026-12-15 for the honest reason that no run since has closed one: this
  run claimed nothing, the second consecutive no-claim day after the six-run
  streak of 12-09 … 12-15. In four
  classes: **15 operator-gated** (a credential, device, order, material, price
  assumption or decision — `ssi:private-profile`, `ssi`'s document row,
  `hermes:surface-attach`, `pocketshop:amazon-path`, `pocketshop:ev-source`,
  `pocketshop:sale-watch`, `anser:corpus-refresh`, `anser` channels, `resume`
  client facts, `youtube:nightly-ingest`, the operator-deferred
  `youtube:long-session-parts` and `weekly-cut`, the Darwin decision, Arete and
  the 8 GB card, `ai-daw`'s GPU host and `ai-daw:second-engine` behind it);
  **6 owner edits inside another bot's lane** (`hermes:needs-vs-record`,
  `skills-declare-orphans` — 8 skills, `kart-racer:needs-decision`,
  `kart-racer:item-definition-gap`, `turbofit:pin-drift`, `turbofit:release-gate`'s
  tag hook); **5 arming rows** (`turbofit:artifact-audit-arm`,
  `kart-racer:roster-sync-arm`, `ai-daw:engine-watch-arm`,
  `ssi:deadline-watch-arm`, `resume:metrics-sweep-arm`); **1 waiting on a first
  artifact** (`ssi:deadline-watch`, on the first deadline row). This loop arms
  nothing, spends nothing, and sends nothing external.
- **The open rows are one page:** `bots/_fleet/owner-worklist.md` groups them by
  who can act and writes out the literal edit for each owner row. Regenerated on
  this run (2026-12-17); the row set and its four classes are unchanged, so the
  only edits are the `ssi` day count and the `hermes` cell the mesh correction
  rewrote. The queues stay authoritative.
- **Gates green at this commit:** `verify_bots.py` 10 bots / 45 skills / 14 loops
  / 0 problems, `senter_agent . --json` parses (105 documents, 106 proposals),
  `pytest` 255 passed / 5 skipped, privacy gate PASS on the staged set. The
  bot-wiki log line carries the same counts.

| Bot | Callsign | Topic | Status | Live loops | Blocked on |
|---|---|---|---|---|---|
| [[bots/bot-wiki/BOT\|bot-wiki]] | Klerik | the method itself | live | 1 | approve arming turbofit's `artifact-audit` at Monday 07:00 — the last step before TurboSouth can be `live` |
| [[bots/hermes/BOT\|hermes]] | Mesh | one Hermes across devices | live | 1 | its own `## Needs` rewrite — the record now answers all three asks (phone `pixel-fold` on GrapheneOS, **signed in 2026-12-01**; MacBook keeps its node role); today's live fault is device-side and it is *not* the MacBook: `omarchy`'s TurboFit stack stopped clean at 12-16 17:46 (`:9443/v1/models` **502**, was 200) and the authority reports `overall: degraded`, while the MacBook is signed in (token refreshes 08:23–08:25) — the "MacBook gateway dead, day 15" reading is retired, see drift |
| [[bots/turbofit/BOT\|turbofit]] | TurboSouth | TurboFit local inference + fit matrix | seeding | 0 | Darwin 125.3 GiB download decision; Arete on the unified ladder; an 8 GB card for the smoke test — repo HEAD `50a81f49` (12-08) still carries no `stale` flag on the 3 re-uploaded sets, and its own new audit found 14 sources undownloadable |
| [[bots/pocketshop/BOT\|pocketshop]] | Binder | MTG card flipping | seeding | 0 | printer IP; eBay token; fee + restock limits; an EV source — MTGStocks publishes box prices, not box EV |
| [[bots/youtube/BOT\|youtube]] | Cutroom | Discord rants → YouTube | seeding | 0 | OBS output path; a 30-minute sample; channel identity |
| [[bots/ai-daw/BOT\|ai-daw]] | Riff | music generation plugin | seeding | 0 | GPU host for ACE-Step; plugin vs existing DAW UI |
| [[bots/anser/BOT\|anser]] | Anser | mod answer bot | seeding | 0 | X read credentials (`xurl` absent, re-probed 2026-12-17); channel list + mention policy |
| [[bots/kart-racer/BOT\|kart-racer]] | Apex | **Nous Racers** — Unity kart racer | seeding | 0 | repo visibility; Unity version; a controller to tune deadzones — and a compile gap the record does not name: `ItemBox.cs` returns `ItemDefinition`, which no file defines (re-read 2026-12-17) |
| [[bots/ssi/BOT\|ssi]] | Beacon | benefits paperwork (two-layer: public template + private profile) | blocked | 0 | private profile not yet created (40 days); documents in hand; any active denial — `appeal-packet` no longer waits on the first one |
| [[bots/resume/BOT\|resume]] | Folio | one client's résumé: ledger, rewrite, tailoring | seeding | 0 | profile shape unconfirmed; `metrics-sweep` run by hand 2026-12-14 and only its arm is left; one-page default undecided |

## What is built, not just specified

| Bot | Working artifact | Proof |
|---|---|---|
| bot-wiki | `scripts/verify_bots.py`, `tools/publish_skills.py`, `fleet-reconcile` cron; `bot-archive` for the lifecycle's other end | 10 bot loaders + the shared `sovthpaw-voice` and `wifi-scanner-control` skills; `bot-reconcile`, `bot-authoring`, `bot-promote`, `bot-archive` all written |
| hermes | the web app and the TurboFit gateway served from the **authority** `omarchy` (443 → `127.0.0.1:9119`, 9443 → `8091`, 9444 → `9127`); `macbook-pro` federated as a TurboFit node; 9 bot profiles | `devices/_mesh.md` re-verified 2026-12-02 — `/api/status` version 0.23.6, gateway running, overall ok; re-probed 2026-12-17 by `mesh-health` — authority **1.0.5**, gateway ok but `overall: degraded`, and `:9443/v1/models` **502** because omarchy's TurboFit stack was stopped clean at 12-16 17:46; the MacBook is signed in (Nous token refreshes 08:23–08:25); `mesh-health` armed 06:30 |
| turbofit | 62 catalog variants + recipes + manifest + matrix; `release-gate` specs campaign coverage; `artifact-audit` run by hand 2026-11-27 | [PR #51](https://github.com/SouthpawIN/turbofit/pull/51), 936 tests pass; the 1,165-cell campaign is the evidence ledger for every `measured` rung; the audit checked all 30 catalog sources against HF HEAD (5 pins behind, 3 re-uploads, 5 new files) into `bots/turbofit/.system/last-audit.md`; the repo has since moved to `50a81f49` (2026-12-08, "fourteen entries could not be downloaded at all — 72 of 86 healthy", which added `scripts/audit-catalog-sources`), and a grep of `references/model-catalog.json` at that HEAD on 2026-12-17 still finds **zero** `stale` flags on the 3 drifted sets |
| pocketshop | `restock_math.py` + `trading_gate.py` decision math; `ev_ingest.py` — a dated EV export (JSON or CSV) into `restock_math.Candidate`s, 30-day and band rules in code; `savings-markets` skill | 46 tests in `bots/pocketshop/tests/` (35 + 11 new); [PR #2](https://github.com/SouthpawIN/pocket-shop/pull/2) for the original EV path; `ev_ingest` proven 2026-12-13 on synthetic exports — sorted candidates, byte-identical repeat, and five refusals (exit 3 missing file / 4 undated, future-dated, non-numeric or within-file duplicate / 5 under three candidates) that write nothing |
| youtube | `scripts/cutroom.py` render + package; `skills/broll-library` (index a b-roll tree, place insets by rule) | 27 tests on synthetic media; broll-library proven 2026-12-12 on 7 generated controls — index byte-identical (`sha256 6fb02b90…`), 3/3 segments placed from 4 clips with no reuse, `insets.json` byte-identical (`sha256 d9b48981…`), and four refusals (2 no video / 3 unreadable clip / 4 malformed segments / 5 no honest match) that write nothing |
| ai-daw | `plugin/` — six `daw_*` tools, adapters (acestep / replicate / dryrun), renderer; `eval/` — the frozen 6-prompt eval harness `engine-watch` runs | 35 tests (28 plugin + 7 eval), real audio via ffmpeg, no weights; the harness run rendered 6/6 on `dryrun` and repeated byte-identically — `bots/ai-daw/.system/last-eval.json`, verdict `unscored - human listen required` until a human scores it |
| anser | `scripts/corpus.py` fetch/cache/cite/refuse | 12 tests, import mode needs no credentials; `faq-distill` skill written 2026-11-11 |
| kart-racer | Unity project at [SouthpawIN/nous-racers](https://github.com/SouthpawIN/nous-racers) (renamed from `nrcu-kart`; default branch `master`): 7 C# scripts + 35-character roster; `.system/roster.md` — the source audit, 71 `[[UNSOURCED]]` markers, 12 needs-decision items; `roster-sync` run by hand 2026-11-29; `skills/item-system` — the `ItemDefinition` contract as `nrcu-items/v1` plus `scripts/item_check.py`, the gate that refuses an undodgeable item or a Nintendo name | 9 roster tests + 19 item-contract tests; `tools/check_project.py` ok; `bots/kart-racer/.system/last-roster-sync.md` — 38 upstream profiles vs 35 entries, byte-identical repeat, errors on a bogus repo; item-system proven 2026-12-15 on a synthetic 4-item table — exit 0 `boost=1 projectile=2 trap=1` with a stable `table_sha256`, and thirteen refusals (2 usage / 3 missing / 4 undodgeable, homing-with-no-dodge, duplicate id, impossible roll range, leader-unreachable, bad vocabulary / 5 under-three or missing archetype / 6 `blue-shell`) that write nothing; **not yet compiled** — the `master` tree re-read 2026-12-16 is still 19 paths with `Assets/Scripts/Items/ItemBox.cs` and no `ItemDefinition.cs`, no `Assets/Scenes/`, and no Unity editor here to build one |
| ssi | `scripts/casefile.py` intake/deadlines/review/fill; `skills/appeal-packet` (denial sidecar + stdlib planner) | 9 tests on synthetic AcroForm PDFs; appeal-packet proven on six synthetic controls — happy path exit 0 with deadline `notice_date + 60`, byte-identical repeat (`sha256 153785a9…`), and four refusals that write nothing (3 / 4 / 2) or write an OVERDUE plan and exit 5 |
| resume | `scripts/resume.py` parse/lint/ledger/keywords/render; `skills/interview-prep` (posting + ledger → interview brief, stdlib planner); `.system/metrics_sweep.py` — the monthly read-only sweep as code | 13 tests on synthetic résumés; a real master linted to 0 errors and rendered to .docx, read back; interview-prep proven on six synthetic controls — exit 0 `sha256 617c554419ac…`, byte-identical repeat, three refusals (2 / 3 / 4) plus an exit 5 honest-gap brief; metrics-sweep run 2026-12-14 — 8 roles / 25 bullets / 30 `[[CONFIRM]]` markers, byte-identical repeat (`sha256 57a98794…`), missing-ledger and role-less-ledger refused, report at `bots/resume/.system/last-metrics-sweep.md` |

## Known drift

- **Only two jobs can move any of this, and both belong to one bot each.**
  `cron/jobs.json` in `default` holds four jobs and no `profiles/<slug>/cron/`
  holds a single one, so the fleet's autonomous runners are `fleet-reconcile`
  (Klerik) and `mesh-health` (which loads `bot-hermes`); the other two are
  infrastructure watchdogs. Eight bots — `ai-daw`, `anser`, `kart-racer`,
  `pocketshop`, `resume`, `ssi`, `turbofit`, `youtube` — have no scheduled
  session at all, and the ninth (`hermes`) runs only a read-only health loop, so
  not one of the six rows filed in another bot's lane or the five arming rows can
  drain without the operator opening that bot's own session. Klerik's boundary
  rule ("never edit another bot's `BOT.md`") is not the bottleneck; the missing
  per-bot runner is.
  Six consecutive reconciles (2026-12-01 … 12-08) claimed nothing; six then
  claimed in a row — `ssi:appeal-packet` (12-09), `resume:interview-prep`
  (12-10), `youtube:broll-library` (12-12), `pocketshop:ev-discovery` (12-13),
  `resume:metrics-sweep` (12-14) and `kart-racer:item-system` (12-15) — and five
  of the six were claimable for the same reason: the artifact was a `SKILL.md`, a
  script or a validated data contract this loop may write, not another bot's
  `BOT.md`. **2026-12-16 broke that streak at six, and not by choice:** every
  one of the 27 open rows was re-read against what it asks the artifact to
  *assert*, and each needs an operator answer, a device, a physical order or
  material, a repo outside this one, another bot's `BOT.md`, or a `cronjob_manage`
  arm. **2026-12-16 broke that streak at six and 2026-12-17 did not restore it:**
  the 27 rows were re-read again against what each artifact must *assert*, and
  each still needs an operator answer, a device, a physical order or material, a
  repo outside this one, another bot's `BOT.md`, or a `cronjob_manage` arm. What
  was re-tested today rather than inherited: `xurl` still absent, both private
  roots still without `ssi/`, `nous-racers` `master` still 19 paths with no
  `ItemDefinition.cs`, and `turbofit`'s `references/model-catalog.json` at its
  newest HEAD `50a81f49` still carrying **zero** `stale` flags. So the run's
  artifact is again the shape of the block: `bots/_fleet/owner-worklist.md`
  regenerated, grouped by who can act, with the literal edit for each — plus the
  mesh correction above, which is the one fact that changed.
- **A test found what reading did not: the ledger's own counts.** Running
  `metrics-sweep` scored Uber `1/3` quantified — as the ledger's Roles table does
  — but no Uber bullet carries a digit; the only "number" in that role is the
  word `Platinum`. One line for the owner, and a reminder that a table's counts
  are a claim like any other.
- **`origin/main` is five commits behind, and the 12-13 push did not establish a habit.**
  GitHub answered `810a08e4` at the start of this run while local HEAD held the
  12-13 skill edit, mesh-health's 12-13 and 12-14 entries, and the 12-14, 12-15
  and 12-16 reconciles (`git rev-list --count origin/main..HEAD` → 5 before this
  commit). `HEAD..origin/main` reads empty and that proves nothing — the count
  that matters is `origin/main..HEAD`. The policy is neither "cron may not push"
  (12-13 disproved that) nor "cron may push" (12-14, 12-15 and 12-16 refused):
  it is decided per run, so a run attempts the push, records which way it went,
  and only then describes the remote. **2026-12-16: refused** — "writes to a
  remote repository … cron jobs run without a user present to approve it" — so
  `origin/main` is the stale copy and the backlog is seven commits (`59732206`,
  mesh-health's 12-16 check, landed while this run drafted) until a session with
  a user pushes.
- **The clones diverge one commit at a time, and the stray outside `bots/` is still
  there.** Both clones arrived at `5a88abb1` with byte-identical `bots/*/.system/`
  trees, then `~/.hermes/wiki` (this run's clone) took `mesh-health`'s 08:29 commit
  `af5cbb57` while this run was reading, so `~/work/agent-wiki` is now one commit
  behind and holds the older `hermes/BOT.md`; nothing was mirrored because
  `.system/` still matches. One untracked file remains and is *not* this loop's to
  move:
  `topics/turbofit/catalog-configuration-checklist.md` (a turbofit benchmark campaign
  page, dated November) sits outside `bots/`, so the git contract leaves it alone —
  noted, not deleted and not committed.
- **`ssi` is 40 days `blocked`** (seeded 2026-11-07) with no human reply, so the
  14-day demote-to-`paused` rule is long overdue. The row is Beacon's BOT.md,
  which only its owner edits, so the demotion stays a one-line owner edit;
  `bot-archive` carries the exact four lines it touches and the unpause ask, so
  the pause and the ask cannot drift apart. Said once, not nightly.
- **`hermes` moved its authority and not its Needs.** Since 2026-11-29 the
  record says `omarchy` is the authority (`https://omarchy.tail6ff78b.ts.net/`,
  gateway `:9443` → 8091, `hermes-vps` retired and offline), yet the BOT.md
  `## Needs from the operator` still asks which devices are on the tailnet, which
  phone OS, and whether the MacBook keeps a local TurboFit node role — all three
  answered in `devices/_mesh.md` (the MacBook *is* a node; on 2026-12-03, 12-04,
  12-06, 12-09, 12-10 and 12-11 its gateway accepted nothing or the host was
  offline, on 12-13 the host read `idle, tx 768 rx 172`, and on 12-16 it was
  listed `idle, tx 808 rx 344` with `:8091` and `:9119` both answering `000`).
  **2026-12-17 supersedes that reading:** the MacBook is `active` and refreshing
  Nous tokens against the authority at 08:23–08:25, so its sign-in was never the
  fault; the thing that is down is `omarchy`'s TurboFit stack, stopped clean at
  12-16 17:46:26 (`:9443/v1/models` **502**), and restarting it is a device-side
  action. Filed as `hermes:needs-vs-record`; owner edit. The 19-day
  `443 → 127.0.0.1:8788` finding is now **moot, not fixed** — the box it was
  recorded on is retired.
- **`kart-racer` index truth is behind its repos.** The game repo was renamed
  `SouthpawIN/nrcu-kart` → `SouthpawIN/nous-racers` while its BOT.md `repos:`
  frontmatter still says `nrcu-kart`, and its Needs still asks for a Unity
  version that `ProjectSettings/ProjectVersion.txt` already fixes at
  `6000.0.32f1`. The roster is stale in one visible place (`turbo-fit` display
  still `Turbo Fit / Sovthpaw`; upstream made **Sovthpaw** primary on
  2026-11-17), **0 of 35 portrait files exist in the repo**, and a `gh api` tree
  read on 2026-12-16 is still 19 paths with `Assets/Scripts/Items/ItemBox.cs` and
  no `Assets/Scenes/` — so there is no cup to hang items on yet. Owner edits,
  staged in `bots/kart-racer/.system/last-roster-sync.md`.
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
- **Undeclared skills** — `ai-daw/stem-separation`, `anser/faq-distill`,
  `turbofit/benchmark-rung`, `turbofit/peer-discovery`, `ssi/appeal-packet`,
  `resume/interview-prep`, `youtube/broll-library`, `kart-racer/item-system`:
  the procedure exists and is unreachable from the bot that owns it. One line per
  owner fixes it — TurboSouth has already proven that twice (`support-verify`,
  `peer-discovery`), Binder once (`savings-markets`).
- **`kart-racer` cannot compile, and its own structural check says it is fine.**
  `ItemBox.cs:13` declares `public ItemDefinition[] table;` and `Take()` returns
  `ItemDefinition`, but `Assets/Scripts/Items/` holds only `ItemBox.cs` — no
  `ItemDefinition.cs` anywhere in the tree (re-read 2026-12-16). `tools/check_project.py`
  requires `ItemBox.cs` and not the type it exposes, so it prints `ok` on a project
  whose first compile ends at a missing class. The contract is written now
  (`skills/item-system`, `nrcu-items/v1`, 19 tests) so the data can be authored and
  gated before an editor exists; the C# asset is Apex's, filed as
  `kart-racer:item-definition-gap`.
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
  `bots/*/.system/` between clones at the start of a run; the two trees were
  byte-identical this run. Both clones were also corrupted together once by an
  interrupted fetch (0-byte loose objects, HEAD unreadable); the repair is
  delete-only-0-byte-objects, `git fetch`, then rebuild the tree from
  `origin/main`, never `reset --hard`.
- **Private-profile pattern.** Where a bot needs household/account/device facts,
  the repo carries only the shape and the loader contract; the values live at
  `$HERMES_PRIVATE/<bot>/` and are never committed. `ssi` is the reference
  implementation (`bots/ssi/.system/profiles/README.md`); `pocketshop` applies it
  to seller identity and tokens, `hermes` to device names, `resume` to the
  client's whole history. A bot that hardcodes such a value in a tracked file is
  drifted, whatever its tests say. The `metrics-sweep` run wrote its report and
  its script into `bots/resume/.system/` — gitignored, and carrying no client
  identifier.
- **`pocketshop` ↔ `ssi` flatbed arbitration** is one table in
  `bots/_fleet/skills/wifi-scanner-control` (07:00–19:00 cards, 19:00–07:00
  documents, `deadline-watch` outranks both), published to
  `$HERMES_HOME/skills/fleet/wifi-scanner-control/`.

## Cross-bot dependencies

- `hermes` (Mesh) must land before `anser` and `ssi` are pleasant: both want to
  be reachable from the phone. That is now one device — `pixel-fold`, signed in
  2026-12-01 and offline 3 d on 2026-12-17 (`pixel-fold-1` is listed and up).
- `pocketshop` and `ssi` share one physical asset: the Wi-Fi printer/scanner.
  `pocketshop` gets it for card flatbeds, `ssi` for documents. Neither may
  reconfigure it without telling the other (queue item in both). The runtime
  contract between them is `bots/_fleet/skills/wifi-scanner-control`.
- `turbofit` computes the local hardware budget that `ai-daw` and `youtube` want
  for local inference. TurboSouth publishes the matrix; the other two read it.
  `omarchy` (2× RTX 3090) is the host — `:8091/v1/models` **200** on 12-16, but its
  `turbofit-*` units were stopped clean at 12-16 17:46 and `:9443/v1/models`
  answers **502** on 12-17 until they are restarted; `christophers-macbook-pro` is
  `active` and signed in but is not serving a gateway — which answers Riff's
  "where does the GPU live" in practice (the 3090 box), and the row still wants it
  written down.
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
