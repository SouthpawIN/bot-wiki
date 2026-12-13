---
type: worklist
title: Owner worklist
updated: 2026-12-13
tags: [fleet, queue, worklist]
---

# Owner worklist

Derived, not authoritative: the eleven `.system/queue.md` files hold the rows.
This page exists because the open rows drained to zero for six consecutive
reconciles (2026-12-01 … 12-08) and the reason was not "no work" — it is that the
work needs a hand this loop does not have: the operator's, or the owning bot's
`BOT.md`. Grouped by who can act, oldest class first. Regenerated each reconcile.

Counts on 2026-12-13: **27 open** — 16 operator-gated, 5 owner edits in another
bot's lane, 4 arming rows, 2 blocked on a first artifact. One row left and one
arrived today, which is why the count did not move: `pocketshop:ev-discovery`
closed on a **tested** blocker (MTGStocks publishes box prices and no box EV, and
its public API is 403'd for unattended polling) plus the code half this loop may
write (`bots/pocketshop/ev_ingest.py`, 11 tests), and `pocketshop:ev-source`
opened in its place with the one decision that survived the test. That is the
fourth claim in a row (`ssi:appeal-packet`, `resume:interview-prep`,
`youtube:broll-library`, this one), and the first that was not a new `SKILL.md`:
its artifact was a module in the bot's own tree, and its old blocker was a claim
with a date on it that no longer held. The other 27 rows still need a credential,
a decision, a device, or another bot's `BOT.md`, and this loop arms nothing,
spends nothing, and edits no BOT.md it does not own.

## A. The operator — 16 rows, no bot can move these

One row can carry several asks (`ssi`'s carries three; `pocketshop`'s Needs
carries printer, token and fees), so this table is longer than 16 lines: it is
the asks, not a second queue.

| Row | What is actually needed |
|---|---|
| `ssi:private-profile` | create `$HERMES_PRIVATE/ssi/profile.md` from `bots/ssi/.system/profiles/README.md`; unblocks Beacon's specific operation and the 07:00 deadline watch. Re-checked 2026-12-10: `/opt/data/.hermes/private/` holds only `resume` |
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
| `anser:corpus-refresh` | `xurl` is not even installed on this container — an app token with read |
| `anser` channels | allowed channel list + mention-only vs unprompted |
| `resume` client facts | confirm the `[[CONFIRM]]` list in `ledger.md` |
| `resume:metrics-sweep` | approve a monthly read-only report |
| `hermes:surface-attach` | Surface (`surface-duo-2`, offline 10d on 2026-12-12) + phone dashboard sign-in, on the devices |
| `turbofit` Darwin | accept or drop the 125.3 GiB mixed quant |
| `turbofit` Arete + 8 GB card | keep or drop the `dense-exception` rung; name the 8 GB card for the streaming smoke test |
| `ai-daw` GPU host | omarchy's 3090s, a LAN endpoint, or neither — `ai-daw:second-engine` waits behind it |
| `kart-racer` controller | one gamepad to tune deadzones against |

## B. The owner bot's `BOT.md` — 5 rows, one-line each

| Row | The literal edit |
|---|---|
| `hermes:needs-vs-record` | Replace Mesh's three 11-07 asks with the record: `pixel-fold`/GrapheneOS signed in 2026-12-01; MacBook keeps its node role, but on 2026-12-13 the host reads `idle, tx 768 rx 172` while `:8091` answers `000` — a gateway restart it has not been given in 12 days — and `omarchy` `:9443` answers `200` with the `100.81.37.77/...` peer row already gone; the one real hold is dashboard sign-in on the phone. |
| `skills-declare-orphans` | Add seven Skills rows: `ai-daw/stem-separation`, `anser/faq-distill`, `turbofit/benchmark-rung`, `turbofit/peer-discovery`, `ssi/appeal-packet`, `resume/interview-prep`, `youtube/broll-library`. |
| `kart-racer:needs-decision` | Add Apex's rights holds — Sovthpaw's own likeness, `ee.dd`'s avatar with no reuse license, six sheets with no stated license — so a build cannot ship a credit screen that claims them. |
| `turbofit:pin-drift` | `stale: true` or repin the 5 rungs on the 3 re-uploaded sets; repin the 2 repos that are behind HEAD with identical bytes. |
| `turbofit:release-gate` | The tag hook exists as `scripts/release-check` but nothing runs it on a tag; wire it. Rules 2–3 still need a `measured` label or numeric tok/s in `references/fit-lists.json`, which it does not carry — that is the owner's half, and a counting-only checker would be a green line that proves nothing. |

## C. Blocked on a first artifact — 2 rows, nothing to do yet

`kart-racer:item-system` (a playable cup) and `ssi:deadline-watch` (a first
deadline row). Each closes the moment its artifact exists; neither is a task.
Three rows have left this class ahead of the artifact they named, because their
artifact is a `SKILL.md` a loop may write: `ssi:appeal-packet` (2026-12-09),
`resume:interview-prep` (2026-12-10) and `youtube:broll-library` (2026-12-12) —
and a fourth left section A today for the same underlying reason, a tested
blocker plus code this loop may write (`pocketshop:ev-discovery`).
For every other row here, ask what the artifact *is* before counting it as
blocked — `item-system` is design prose that Apex's own sequencing rule defers
until drift feel exists, and `deadline-watch` is an arm. `item-system` was
re-tested today and is not claimable here for a second, harder reason: the
container has no C# toolchain (`dotnet`, `mono`, `csc` all absent), so an item
system could be written but never compiled or proven, and shipping unrun code
into a repo that has never been opened in Unity is the worse artifact.

## D. Arming — 4 rows, `cronjob_manage` only

Every manual half is already done and evidenced except `ssi`'s, whose gate is the
missing private profile; what is left for the other three is the job plus the
`spec` → `live` row in the owning BOT.md.

| Row | Schedule | Evidence already on disk |
|---|---|---|
| `turbofit:artifact-audit-arm` | `0 7 * * 1` | `bots/turbofit/.system/last-audit.md` (2026-11-27, gate met 3/3) |
| `kart-racer:roster-sync-arm` | `0 8 * * 1` | `bots/kart-racer/.system/last-roster-sync.md` (2026-11-29) |
| `ai-daw:engine-watch-arm` | `0 9 1 * *` | `bots/ai-daw/.system/last-eval.json` (2026-11-28, `dryrun` only) |
| `ssi:deadline-watch-arm` | `0 7 * * *` | none — waits on the private profile |

## The one decision that moves the most

`turbofit:artifact-audit-arm`. It is the only arming row whose evidence is
complete, it is the last step before TurboSouth can be `live`, and it is
read-only (Hugging Face revision check, HTTP 429 stops the run). Say yes and the
fleet has a third autonomous runner instead of two.
