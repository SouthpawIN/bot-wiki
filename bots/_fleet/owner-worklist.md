---
type: worklist
title: Owner worklist
updated: 2026-12-17
tags: [fleet, queue, worklist]
---

# Owner worklist

Derived, not authoritative: the eleven `.system/queue.md` files hold the rows.
This page exists because the open rows drained to zero for six consecutive
reconciles (2026-12-01 … 12-08) and the reason was not "no work" — it is that the
work needs a hand this loop does not have: the operator's, or the owning bot's
`BOT.md`. Grouped by who can act, oldest class first. Regenerated each reconcile.

Counts on 2026-12-17: **27 open** — 15 operator-gated, 6 owner edits in another
bot's lane, 5 arming rows, 1 blocked on a first artifact. The count did not move
from 12-15 and neither did any row's class, which is the finding of this run:
**the six-run claim streak ended on 12-16 and 12-17 is the second day nothing is
claimable** — not because nothing was looked for. Each row was re-read against
what its artifact must *assert* rather than what is easy to count, and each needs
an operator answer, a device, a physical order, a repo outside this one, another
bot's `BOT.md`, or a `cronjob_manage` arm. Four blockers were re-tested today
instead of inherited: `command -v xurl` still finds no CLI; `/opt/data/private/`
still does not exist and `/opt/data/.hermes/private/` still holds only `resume`;
the GitHub tree API on `nous-racers` still lists 19 paths with no
`ItemDefinition.cs` and no `Assets/Scenes/`; and `references/model-catalog.json`
at turbofit's newest HEAD `50a81f49` (2026-12-08) still carries **zero** `stale`
flags on the three re-uploaded sets. The mesh did change, and the correction
matters: the MacBook is `active` and refreshing Nous tokens at 08:23–08:25, while
`omarchy`'s `turbofit-*` units were stopped clean at 12-16 17:46 and
`:9443/v1/models` answers **502** — the fault is the authority's stack, not the
MacBook's sign-in. This loop arms nothing, spends nothing, and edits no BOT.md it
does not own.

## A. The operator — 15 rows, no bot can move these

One row can carry several asks (`ssi`'s carries three; `pocketshop`'s Needs
carries printer, token and fees), so this table is longer than 15 lines: it is
the asks, not a second queue.

| Row | What is actually needed |
|---|---|
| `ssi:private-profile` | create `$HERMES_PRIVATE/ssi/profile.md` from `bots/ssi/.system/profiles/README.md`; unblocks Beacon's specific operation and the 07:00 deadline watch. Re-checked 2026-12-17 (40 days): `/opt/data/private/` does not exist, `/opt/data/.hermes/private/` holds only `resume`, and there is no `bots/ssi/cases/` at all |
| `ssi` documents | drop scans in `$HERMES_PRIVATE/ssi/inbox/`; any active denial or appeal deadline outranks everything |
| `youtube:long-session-parts` | deferred 2026-11-16; reopen when a raw OBS session exists |
| `youtube:weekly-cut` | the same material — no manual render can pass on synthetic media |
| `youtube:nightly-ingest` | OBS output dir on omarchy + whether the box can push over the tailnet |
| `youtube` channel identity | one channel, or split by topic |
| `pocketshop` printer | model + IP, into CUPS, `scanimage -L` sees it (shared with `ssi`) |
| `pocketshop` eBay | `get_ebay_token.py` on omarchy → refresh token in `.env` |
| `pocketshop` fees | confirm 13.25 % + $0.30, PWE $0.73 vs tracked $4.50, restock ceiling |
| `pocketshop:amazon-path` | real drafts or CSV export, per card class |
| `pocketshop:ev-source` | name the permitted EV source and drop a dated export (`set, product, ev, ev_as_of` as JSON or CSV) — the ingest is built and tested; MTGStocks has **no EV field** (probed 2026-12-13), only box prices, and 20 "Booster Box" products sit in the $150–$250 band, so the band is not the problem |
| `pocketshop:sale-watch` | an order must exist before this arms |
| `anser:corpus-refresh` | **probed 2026-12-17**: `xurl` is not installed on this container at all (`command -v xurl` → not found, and neither private root holds X material) — an app token or an API key with read is the only fix |
| `anser` channels | allowed channel list + mention-only vs unprompted |
| `resume` client facts | confirm the `[[CONFIRM]]` list in `ledger.md` — the 2026-12-14 sweep names the highest-value one: the alcohol-service and food-handler certifications, held-or-not and expiry dates. Also one ledger drift: the Roles table scores Uber `1/3` quantified while no Uber bullet carries a digit |
| `hermes:surface-attach` | Surface (`surface-duo-2`, offline since 12-16 — last seen 1 d) + phone dashboard sign-in, on the devices |
| `turbofit` Darwin | accept or drop the 125.3 GiB mixed quant |
| `turbofit` Arete + 8 GB card | keep or drop the `dense-exception` rung; name the 8 GB card for the streaming smoke test |
| `ai-daw` GPU host | omarchy's 3090s, a LAN endpoint, or neither — `ai-daw:second-engine` waits behind it |
| `kart-racer` controller | one gamepad to tune deadzones against |

## B. The owner bot's `BOT.md` — 6 rows, one-line each

| Row | The literal edit |
|---|---|
| `hermes:needs-vs-record` | Replace Mesh's three 11-07 asks with the record: `pixel-fold`/GrapheneOS signed in 2026-12-01; the MacBook keeps its node role and on 2026-12-17 is `active` and refreshing Nous tokens at 08:23–08:25, so its sign-in is not the hold; what is down is `omarchy`'s `turbofit-*` stack (clean stop 12-16 17:46), leaving `:9443/v1/models` at `502` until restarted — device-side, not a bot's; the one real hold left is dashboard sign-in on the phone. |
| `skills-declare-orphans` | Add eight Skills rows: `ai-daw/stem-separation`, `anser/faq-distill`, `turbofit/benchmark-rung`, `turbofit/peer-discovery`, `ssi/appeal-packet`, `resume/interview-prep`, `youtube/broll-library`, `kart-racer/item-system`. |
| `kart-racer:needs-decision` | Add Apex's rights holds — Sovthpaw's own likeness, `ee.dd`'s avatar with no reuse license, six sheets with no stated license — so a build cannot ship a credit screen that claims them. |
| `kart-racer:item-definition-gap` | Add `Assets/Scripts/Items/ItemDefinition.cs` as a `ScriptableObject` with `id`, `label`, `archetype`, `targeting`, `travel`, `hit_response`, `duration_s`, `cooldown_s`, `counterplay[]` and the `roll` block — the exact fields `skills/item-system/scripts/item_check.py` validates as `nrcu-items/v1` — and add it to `tools/check_project.py`'s REQUIRED list in the same edit, because that gate prints `ok` on a tree that cannot compile (re-read 2026-12-17: 19 paths, no `ItemDefinition.cs`). |
| `turbofit:pin-drift` | `stale: true` or repin the 5 rungs on the 3 re-uploaded sets (`Qwen3.8-27B` Q4_K_M 18.97 → 19.40 GB, `MiniMax-M3` UD-Q4_K_M shard 1 8.2 MB → 904.8 MB, `Laguna-S-2.1` Q4_K_M 75.17 → 96.03 GB); repin the 2 repos that are behind HEAD with identical bytes. No `stale` flag exists in `references/model-catalog.json` at HEAD `50a81f49` (2026-12-08) as of 2026-12-17. |
| `turbofit:release-gate` | The tag hook exists as `scripts/release-check` but nothing runs it on a tag; wire it. Rules 2–3 still need a `measured` label or numeric tok/s in `references/fit-lists.json`, which it does not carry — that is the owner's half, and a counting-only checker would be a green line that proves nothing. |

## C. Blocked on a first artifact — 1 row, nothing to do yet

`ssi:deadline-watch` waits on a first row in `cases/_deadlines.md`; it closes the
moment the artifact exists. Six rows have left this class ahead of the artifact
they named, because their artifact is a `SKILL.md` or a script a loop may write:
`ssi:appeal-packet` (12-09), `resume:interview-prep` (12-10),
`youtube:broll-library` (12-12), `pocketshop:ev-discovery` (12-13),
`resume:metrics-sweep` (12-14) and `kart-racer:item-system` (12-15). That was the
streak which ended on 2026-12-16: for every row here, ask what the artifact *is*
before counting it as blocked, and note that what remains in this class is an arm
gated on data the operator has not produced.

## D. Arming — 5 rows, `cronjob_manage` only

Every manual half is done and evidenced except `ssi`'s, whose gate is the missing
private profile; what is left for the other four is the job plus the `spec` →
`live` row in the owning BOT.md.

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
