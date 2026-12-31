---
type: worklist
title: Owner worklist
updated: 2026-12-31
tags: [fleet, queue, worklist]
---

# Owner worklist

Derived, not authoritative: the eleven `.system/queue.md` files hold the rows.
This page exists because a queue of rows nobody can act on reads as an idle fleet
when it is a blocked one: every open row needs a hand this loop does not have —
the operator's, or the owning bot's `BOT.md`. Grouped by who can act.
Regenerated each reconcile.

Counts on 2026-12-31: **26 open** — 13 operator-gated, 6 owner edits in another
bot's lane or another repo, 7 arming rows. Unchanged from 12-20 through 12-31:
nothing was closed and nothing was filed, because **every row resolves to a hand
this loop does not have**. That is the eleventh consecutive no-claim run (12-18
closed `youtube:nightly-ingest`), and the honest reading is not "the queue is
clean" but "the queue is all operator": no row's artifact is a file this clone
may write. One row got *closer* without closing — TurboSouth's own 2026-12-23
owner edit (`cab66d27`) declared `benchmark-rung` and `peer-discovery` in its
Skills table, so `skills-declare-orphans` is six skills, not eight.
The one row that reads claimable — `youtube:weekly-cut`, "arm after one manual
render" — is not: Cutroom's `continuity.md` requires calibration "on one real
session rather than synthetic audio", so a synthetic render would be a green line
that proves nothing. What each owner row needs is written out below as the
literal edit, because a paragraph of diagnosis is read by nobody who can act.

Blockers re-tested on 2026-12-31 rather than inherited: `command -v xurl` still
finds no CLI and neither private root holds X material; `/opt/data/private/` does
not exist and `/opt/data/.hermes/private/` holds only `resume`; `bots/ssi/.system/`
still has no `cases/`; the GitHub tree API on `nous-racers` lists **25 entries**
(13 blobs + 12 directories) at `e8bb05a3` (11-16) with no `ItemDefinition.cs`
and no `Assets/Scenes/`; `turbofit` `main` HEAD is still `75628d18` (12-23) — the
catalog read there (**104 models**, 64,040 bytes, **zero** `stale` flags, pins on
MiniMax-M3 / Laguna-S-2.1 / GLM-5.3-Maya / Inkling-2-Mini unchanged from
`50a81f49`) was not re-read this run, so `turbofit:pin-drift` still stands; there
is no `/opt/data/media/` on this box at all, so `youtube`'s two material rows are
real.
The **SOCKS relay on `:1055` answers** — the 12-17/12-18 claim that it was not
listening was wrong — so the mesh record below was measured, not inherited; the
latest is hermes' `mesh-health` run of **12-31** (20:09 UTC, `5c88d0fb`): vps
`/api/status` **1.1.2** `overall: ok`, dashboard `ok` with
`recent_unhandled_errors` **0**, platforms 2/2, `gateway_state: draining`; the
container suspended 12-30 23:23:29 → 20:06:48 (20 h 43 m, `catch_up` dispatch at
20:07:09); control-plane map stale at hermes' 20:07 read (day 2) and synced again
at this run's 20:19 read (`Self.Online: true`, `Health: []`).
Authority `omarchy` `/api/status` **1.1.2** (release 2026.12.31) `overall: ok`,
`:9443/v1/models` **200**, `omarchy:8091/v1/models` **200** (re-probed 20:19). The
TurboFit units were last read **active** as user `sovthpaw`'s on 12-25
(`sudo -u sovthpaw XDG_RUNTIME_DIR=/run/user/1000 systemctl --user is-active
turbofit-gateway hermes-gateway` → `active`, `active`; as `root` they read
`inactive` — wrong user, not a stopped stack), with 8091 + 8095 listening. The
MacBook is listed **active** again at 20:19 (hermes' 20:07 read had it offline
23 h) but its `100.81.37.77:8091` still refuses (`000`), so federation stays off.
Tailnet: `omarchy`, `christophers-macbook-pro`, `chriss-s10` online (3 peers);
`pixel-fold-1` offline 1 d, `surface-duo-2` offline 4 d, `pixel-fold` offline
**17 d**.
This loop arms nothing, spends nothing, and edits no BOT.md it does not own.

## A. The operator — 13 rows, no bot can move these

One row can carry several asks (`ssi`'s carries three; `pocketshop`'s Needs
carries printer, token and fees), so this table is longer than 13 lines: it is
the asks, not a second queue.

| Row | What is actually needed |
|---|---|
| `ssi:private-profile` | create `$HERMES_PRIVATE/ssi/profile.md` from `bots/ssi/.system/profiles/README.md`; unblocks Beacon's specific operation. Re-checked 2026-12-31 (**54 days**): `/opt/data/private/` does not exist, `/opt/data/.hermes/private/` holds only `resume`, and there is no `bots/ssi/cases/` at all |
| `ssi` documents | drop scans in `$HERMES_PRIVATE/ssi/inbox/`; any active denial or appeal deadline outranks everything |
| `youtube:long-session-parts` | deferred 2026-11-16; reopen when a raw OBS session exists |
| `youtube:weekly-cut` | the same material — no manual render can pass on synthetic media, and `/opt/data/media/` does not exist on this box. The arm also needs the OBS output dir on omarchy (and whether the box can push over the tailnet) |
| `youtube` channel identity | one channel, or split by topic |
| `pocketshop` printer | model + IP, into CUPS, `scanimage -L` sees it (shared with `ssi`) |
| `pocketshop` eBay | `get_ebay_token.py` on omarchy → refresh token in `.env` |
| `pocketshop` fees | confirm 13.25 % + $0.30, PWE $0.73 vs tracked $4.50, restock ceiling |
| `pocketshop:amazon-path` | real drafts or CSV export, per card class |
| `pocketshop:ev-source` | name the permitted EV source and drop a dated export (`set, product, ev, ev_as_of` as JSON or CSV) — the ingest is built and tested; MTGStocks has **no EV field** (probed 2026-12-13), only box prices, and 20 "Booster Box" products sit in the $150–$250 band, so the band is not the problem |
| `pocketshop:sale-watch` | an order must exist before this arms |
| `anser:corpus-refresh` | **probed 2026-12-31**: `xurl` is not installed on this container at all (`command -v xurl` → not found, and neither private root holds X material) — an app token or an API key with read is the only fix |
| `anser` channels | allowed channel list + mention-only vs unprompted |
| `resume` client facts | confirm the `[[CONFIRM]]` list in `ledger.md` — the 2026-12-14 sweep names the highest-value one: the alcohol-service and food-handler certifications, held-or-not and expiry dates. Also one ledger drift: the Roles table scores Uber `1/3` quantified while no Uber bullet carries a digit |
| `hermes:surface-attach` | Surface (`surface-duo-2`, back on the tailnet since 12-23 — now **online**) + phone dashboard sign-in, on the devices |
| `turbofit` Darwin | accept or drop the 125.3 GiB mixed quant |
| `turbofit` Arete + 8 GB card | keep or drop the `dense-exception` rung; name the 8 GB card for the streaming smoke test |
| `ai-daw` GPU host | omarchy's 3090s (serving TurboFit on `:8091`), a LAN endpoint, or neither — `ai-daw:second-engine` waits behind it |
| `kart-racer` controller | one gamepad to tune deadzones against |

## B. The owner bot's `BOT.md` — 6 rows, one-line each

| Row | The literal edit |
|---|---|
| `hermes:needs-vs-record` | Replace Mesh's three 11-07 asks with the record: `pixel-fold`/GrapheneOS signed in 2026-12-01 (offline 17 d on 12-31); the MacBook keeps its node role and is a signed-in node, so its sign-in is not the hold — it is listed active again 12-31 and its `:8091` gateway still refuses (`000`), a separate device-side item; `omarchy`'s TurboFit provider is **serving** (`:9443/v1/models` 200, `auto` → `qwen4-35b-a3b`, re-measured 2026-12-31, stack last read active as user `sovthpaw`'s units on 12-25), so no restart is owed; the one real hold left is dashboard sign-in on the phone. |
| `skills-declare-orphans` | Add six Skills rows: `ai-daw/stem-separation`, `anser/faq-distill`, `ssi/appeal-packet`, `resume/interview-prep`, `youtube/broll-library`, `kart-racer/item-system`. (TurboSouth closed two of the eight itself on 2026-12-23: `turbofit/benchmark-rung`, `turbofit/peer-discovery`.) |
| `kart-racer:needs-decision` | Add Apex's rights holds — Sovthpaw's own likeness, `ee.dd`'s avatar with no reuse license, six sheets with no stated license — so a build cannot ship a credit screen that claims them. |
| `kart-racer:item-definition-gap` | Add `Assets/Scripts/Items/ItemDefinition.cs` as a `ScriptableObject` with `id`, `label`, `archetype`, `targeting`, `travel`, `hit_response`, `duration_s`, `cooldown_s`, `counterplay[]` and the `roll` block — the exact fields `skills/item-system/scripts/item_check.py` validates as `nrcu-items/v1` — and add it to `tools/check_project.py`'s REQUIRED list in the same edit, because that gate prints `ok` on a tree that cannot compile (re-read 2026-12-31: 13 blobs + 12 directories at `e8bb05a3`, no `ItemDefinition.cs`). |
| `turbofit:pin-drift` | `stale: true` or repin the 5 rungs on the 3 re-uploaded sets (`Qwen3.8-27B` Q4_K_M 18.97 → 19.40 GB, `MiniMax-M3` UD-Q4_K_M shard 1 8.2 MB → 904.8 MB, `Laguna-S-2.1` Q4_K_M 75.17 → 96.03 GB); repin the 2 repos that are behind HEAD with identical bytes. No `stale` flag exists in `references/model-catalog.json` at HEAD `75628d18` (104 models, 64,040 bytes, checked 2026-12-23), and the pins on those four sources are unchanged from `50a81f49`. |
| `turbofit:release-gate` | The tag hook exists as `scripts/release-check` but nothing runs it on a tag; wire it. Rules 2–3 still need a `measured` label or numeric tok/s in `references/fit-lists.json`, which it does not carry — that is the owner's half, and a counting-only checker would be a green line that proves nothing. |

## C. Arming — 7 rows, `cronjob_manage` only

Every manual half is done and evidenced except `ssi`'s, whose gate is the missing
private profile, and `youtube:weekly-cut`'s, which needs source material; what is
left for the others is the job plus the `spec` → `live` row in the owning
BOT.md. `youtube:nightly-ingest` now joins this class in everything but name —
its evidence is `bots/youtube/.system/last-ingest.md` (2026-12-18, gate met 3/3)
and its job is still the operator's.

| Row | Schedule | Evidence already on disk |
|---|---|---|
| `turbofit:artifact-audit-arm` | `0 7 * * 1` | `bots/turbofit/.system/last-audit.md` (2026-11-27, gate met 3/3) |
| `kart-racer:roster-sync-arm` | `0 8 * * 1` | `bots/kart-racer/.system/last-roster-sync.md` (2026-11-29) |
| `ai-daw:engine-watch-arm` | `0 9 1 * *` | `bots/ai-daw/.system/last-eval.json` (2026-11-28, `dryrun` only) |
| `resume:metrics-sweep-arm` | `0 8 1 * *` | `bots/resume/.system/last-metrics-sweep.md` (2026-12-14, gate met 3/3) |
| `ssi:deadline-watch-arm` | `0 7 * * *` | none — waits on the private profile |
| `ssi:deadline-watch` | daily 07:00 | the same row in Beacon's own queue; it moves with the profile, not with a job |
| `youtube:weekly-cut` | `0 10 * * 0` | none — no manual render can pass without a session to cut |

## The one decision that moves the most

`turbofit:artifact-audit-arm`. It is the only arming row whose evidence is
complete, it is the last step before TurboSouth can be `live`, and it is
read-only (Hugging Face revision check, HTTP 429 stops the run). Say yes and the
fleet has a third autonomous runner instead of two. `resume:metrics-sweep-arm` is
second and cheaper: a monthly read-only report whose first instalment is already
written.
