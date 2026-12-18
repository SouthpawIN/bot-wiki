---
type: worklist
title: Owner worklist
updated: 2026-12-18
tags: [fleet, queue, worklist]
---

# Owner worklist

Derived, not authoritative: the eleven `.system/queue.md` files hold the rows.
This page exists because a queue of rows nobody can act on reads as an idle fleet
when it is a blocked one: every open row needs a hand this loop does not have —
the operator's, or the owning bot's `BOT.md`. Grouped by who can act.
Regenerated each reconcile.

Counts on 2026-12-18: **26 open** — 15 operator-gated, 6 owner edits in another
bot's lane, 5 arming rows. Down from 27 because **`youtube:nightly-ingest` was
closed** this run: for six weeks it read "arm after the OBS path exists", and the
path turned out to gate one input, not the work — the ingest step the loop names
did not exist as code (`cutroom.py` had probe → package and no way in), so it was
written and proven at `bots/youtube/scripts/ingest.py` with
`bots/youtube/.system/last-ingest.md` behind it. That is the seventh claim that
left this page ahead of its named artifact, and the same rule applied: read what
the artifact must *assert*, not what is easy to count. What remains was re-read
row by row and each still needs an operator answer, a device, a material, a repo
outside this one, another bot's `BOT.md`, or a `cronjob_manage` arm.

Blockers re-tested today rather than inherited: `command -v xurl` finds no CLI
and neither private root holds X material; `/opt/data/private/` does not exist
and `/opt/data/.hermes/private/` holds only `resume`; the GitHub tree API on
`nous-racers` lists **13 files** with no `ItemDefinition.cs` and no
`Assets/Scenes/`; `references/model-catalog.json` at turbofit's newest HEAD
`50a81f49` carries **zero** `stale` flags, though that commit did repoint 14 dead
pins (86/86 healthy by its own audit); and the tailnet roster reads `omarchy`
`idle, tx 30,560 rx 36,168` and the MacBook `idle, tx 404 rx 172`. The SOCKS
relay on `:1055` is **not listening**, so no HTTP probe was possible today and no
`000` below is an observation from this run. This loop arms nothing, spends
nothing, and edits no BOT.md it does not own.

## A. The operator — 15 rows, no bot can move these

One row can carry several asks (`ssi`'s carries three; `pocketshop`'s Needs
carries printer, token and fees), so this table is longer than 15 lines: it is
the asks, not a second queue.

| Row | What is actually needed |
|---|---|
| `ssi:private-profile` | create `$HERMES_PRIVATE/ssi/profile.md` from `bots/ssi/.system/profiles/README.md`; unblocks Beacon's specific operation. Re-checked 2026-12-18 (**41 days**): `/opt/data/private/` does not exist, `/opt/data/.hermes/private/` holds only `resume`, and there is no `bots/ssi/cases/` at all |
| `ssi` documents | drop scans in `$HERMES_PRIVATE/ssi/inbox/`; any active denial or appeal deadline outranks everything |
| `ssi:deadline-watch` | one row in `cases/_deadlines.md` — it needs the same private profile and a notice, so it left the "first artifact" class and joined this one |
| `youtube:long-session-parts` | deferred 2026-11-16; reopen when a raw OBS session exists |
| `youtube:weekly-cut` | the same material — no manual render can pass on synthetic media. `youtube:nightly-ingest` closed 2026-12-18, but its arm still needs the OBS output dir on omarchy (and whether the box can push over the tailnet) |
| `youtube` channel identity | one channel, or split by topic |
| `pocketshop` printer | model + IP, into CUPS, `scanimage -L` sees it (shared with `ssi`) |
| `pocketshop` eBay | `get_ebay_token.py` on omarchy → refresh token in `.env` |
| `pocketshop` fees | confirm 13.25 % + $0.30, PWE $0.73 vs tracked $4.50, restock ceiling |
| `pocketshop:amazon-path` | real drafts or CSV export, per card class |
| `pocketshop:ev-source` | name the permitted EV source and drop a dated export (`set, product, ev, ev_as_of` as JSON or CSV) — the ingest is built and tested; MTGStocks has **no EV field** (probed 2026-12-13), only box prices, and 20 "Booster Box" products sit in the $150–$250 band, so the band is not the problem |
| `pocketshop:sale-watch` | an order must exist before this arms |
| `anser:corpus-refresh` | **probed 2026-12-18**: `xurl` is not installed on this container at all (`command -v xurl` → not found, and neither private root holds X material) — an app token or an API key with read is the only fix |
| `anser` channels | allowed channel list + mention-only vs unprompted |
| `resume` client facts | confirm the `[[CONFIRM]]` list in `ledger.md` — the 2026-12-14 sweep names the highest-value one: the alcohol-service and food-handler certifications, held-or-not and expiry dates. Also one ledger drift: the Roles table scores Uber `1/3` quantified while no Uber bullet carries a digit |
| `hermes:surface-attach` | Surface (`surface-duo-2`, offline since 12-16 — last seen 2 d) + phone dashboard sign-in, on the devices |
| `turbofit` Darwin | accept or drop the 125.3 GiB mixed quant |
| `turbofit` Arete + 8 GB card | keep or drop the `dense-exception` rung; name the 8 GB card for the streaming smoke test |
| `ai-daw` GPU host | omarchy's 3090s, a LAN endpoint, or neither — `ai-daw:second-engine` waits behind it |
| `kart-racer` controller | one gamepad to tune deadzones against |

## B. The owner bot's `BOT.md` — 6 rows, one-line each

| Row | The literal edit |
|---|---|
| `hermes:needs-vs-record` | Replace Mesh's three 11-07 asks with the record: `pixel-fold`/GrapheneOS signed in 2026-12-01; the MacBook keeps its node role and is signed in, so its sign-in is not the hold; what is down is `omarchy`'s `turbofit-*` stack (clean stop 12-16 17:46), leaving `:9443/v1/models` at `502` until restarted — device-side, not a bot's; the one real hold left is dashboard sign-in on the phone. |
| `skills-declare-orphans` | Add eight Skills rows: `ai-daw/stem-separation`, `anser/faq-distill`, `turbofit/benchmark-rung`, `turbofit/peer-discovery`, `ssi/appeal-packet`, `resume/interview-prep`, `youtube/broll-library`, `kart-racer/item-system`. |
| `kart-racer:needs-decision` | Add Apex's rights holds — Sovthpaw's own likeness, `ee.dd`'s avatar with no reuse license, six sheets with no stated license — so a build cannot ship a credit screen that claims them. |
| `kart-racer:item-definition-gap` | Add `Assets/Scripts/Items/ItemDefinition.cs` as a `ScriptableObject` with `id`, `label`, `archetype`, `targeting`, `travel`, `hit_response`, `duration_s`, `cooldown_s`, `counterplay[]` and the `roll` block — the exact fields `skills/item-system/scripts/item_check.py` validates as `nrcu-items/v1` — and add it to `tools/check_project.py`'s REQUIRED list in the same edit, because that gate prints `ok` on a tree that cannot compile (re-read 2026-12-18: 13 files, no `ItemDefinition.cs`). |
| `turbofit:pin-drift` | `stale: true` or repin the 5 rungs on the 3 re-uploaded sets (`Qwen3.8-27B` Q4_K_M 18.97 → 19.40 GB, `MiniMax-M3` UD-Q4_K_M shard 1 8.2 MB → 904.8 MB, `Laguna-S-2.1` Q4_K_M 75.17 → 96.03 GB); repin the 2 repos that are behind HEAD with identical bytes. No `stale` flag exists in `references/model-catalog.json` at HEAD `50a81f49` as of 2026-12-18, even though that commit repointed the 14 dead pins. |
| `turbofit:release-gate` | The tag hook exists as `scripts/release-check` but nothing runs it on a tag; wire it. Rules 2–3 still need a `measured` label or numeric tok/s in `references/fit-lists.json`, which it does not carry — that is the owner's half, and a counting-only checker would be a green line that proves nothing. |

## C. Arming — 5 rows, `cronjob_manage` only

Every manual half is done and evidenced except `ssi`'s, whose gate is the missing
private profile; what is left for the other four is the job plus the `spec` →
`live` row in the owning BOT.md. `youtube:nightly-ingest` now joins this class in
everything but name — its evidence is `bots/youtube/.system/last-ingest.md`
(2026-12-18, gate met 3/3) and its job is still the operator's.

| Row | Schedule | Evidence already on disk |
|---|---|---|
| `turbofit:artifact-audit-arm` | `0 7 * * 1` | `bots/turbofit/.system/last-audit.md` (2026-11-27, gate met 3/3) |
| `kart-racer:roster-sync-arm` | `0 8 * * 1` | `bots/kart-racer/.system/last-roster-sync.md` (2026-11-29) |
| `ai-daw:engine-watch-arm` | `0 9 1 * *` | `bots/ai-daw/.system/last-eval.json` (2026-11-28, `dryrun` only) |
| `resume:metrics-sweep-arm` | `0 8 1 * *` | `bots/resume/.system/last-metrics-sweep.md` (2026-12-14, gate met 3/3) |
| `ssi:deadline-watch-arm` | `0 7 * * *` | none — waits on the private profile |

## The one decision that moves the most

`turbofit:artifact-audit-arm`. It is the only arming row whose evidence is
complete, it is the last step before TurboSouth can be `live`, and it is
read-only (Hugging Face revision check, HTTP 429 stops the run). Say yes and the
fleet has a third autonomous runner instead of two. `resume:metrics-sweep-arm` is
second and cheaper: a monthly read-only report whose first instalment is already
written.
