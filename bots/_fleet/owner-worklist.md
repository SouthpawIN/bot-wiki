---
type: worklist
title: Owner worklist
updated: 2026-12-06
tags: [fleet, queue, worklist]
---

# Owner worklist

Derived, not authoritative: the eleven `.system/queue.md` files hold the rows.
This page exists because 30 open rows have drained to zero for five consecutive
reconciles (2026-12-01 … 12-06) and the reason is not "no work" — it is that the
work needs a hand this loop does not have: the operator's, or the owning bot's
`BOT.md`. Grouped by who can act, oldest class first. Regenerated each reconcile.

Counts on 2026-12-06: **30 open** — 14 operator-gated, 6 owner edits in another
bot's lane, 6 blocked on a first artifact, 4 arming rows. Klerik claims none of
them: every one needs a credential, a decision, a device, or another bot's
`BOT.md`, and this loop arms nothing, spends nothing, and edits no BOT.md it does
not own.

## A. The operator — 14 rows, no bot can move these

One row can carry several asks (`ssi`'s carries three; `pocketshop`'s Needs
carries printer, token and fees), so this table is longer than 14 lines: it is
the asks, not a second queue.

| Row | What is actually needed |
|---|---|
| `ssi:private-profile` | create `$HERMES_PRIVATE/ssi/profile.md` from `bots/ssi/.system/profiles/README.md`; unblocks Beacon + `ssi:appeal-packet` + the 07:00 deadline watch |
| `ssi` documents | drop scans in `$HERMES_PRIVATE/ssi/inbox/` |
| `ssi` denial | any active denial or appeal deadline — outranks everything |
| `youtube:long-session-parts` | deferred 2026-11-16; reopen when a raw OBS session exists |
| `youtube:nightly-ingest` | OBS output dir on omarchy + whether the box can push over the tailnet |
| `youtube` channel identity | one channel, or split by topic |
| `pocketshop` printer | model + IP, into CUPS, `scanimage -L` sees it (shared with `ssi`) |
| `pocketshop` eBay | `get_ebay_token.py` on omarchy → refresh token in `.env` |
| `pocketshop` fees | confirm 13.25 % + $0.30, PWE $0.73 vs tracked $4.50, restock ceiling |
| `pocketshop:amazon-path` | real drafts or CSV export, per card class |
| `pocketshop:ev-discovery` | MTGStocks is behind a bot wall (probed 2026-12-06: `302`→`202`, zero-byte body) — needs an access path, not a retry |
| `pocketshop:sale-watch` | an order must exist before this arms |
| `anser` X access | `xurl` is not even installed on this container — an app token with read |
| `anser` channels | allowed channel list + mention-only vs unprompted |
| `resume` client facts | confirm the `[[CONFIRM]]` list in `ledger.md` |
| `resume:metrics-sweep` | approve a monthly read-only report |
| `hermes:surface-attach` | Surface (`surface-duo-2`, offline 4d) + phone dashboard sign-in, on the devices |
| `turbofit` Darwin | accept or drop the 125.3 GiB mixed quant |
| `ai-daw` GPU host | omarchy's 3090s, a LAN endpoint, or neither |
| `kart-racer` controller | one gamepad to tune deadzones against |

## B. The owner bot's `BOT.md` — 6 rows, one-line each

| Row | The literal edit |
|---|---|
| `hermes:needs-vs-record` | Replace Mesh's three 11-07 asks with the record: `pixel-fold`/GrapheneOS signed in 2026-12-01; MacBook keeps its node role but its `:8091` refused again on 2026-12-06 (day 6) while `omarchy` answers `200`; the one real hold is dashboard sign-in on the phone. |
| `skills-declare-orphans` | Add four Skills rows: `ai-daw/stem-separation`, `anser/faq-distill`, `turbofit/benchmark-rung`, `turbofit/peer-discovery`. |
| `kart-racer:needs-decision` | Add Apex's rights holds — Sovthpaw's own likeness, `ee.dd`'s avatar with no reuse license, six sheets with no stated license — so a build cannot ship a credit screen that claims them. |
| `turbofit:pin-drift` | `stale: true` or repin the 5 rungs on the 3 re-uploaded sets; repin the 2 repos that are behind HEAD with identical bytes. |
| `ai-daw:second-engine` | One non-ACE-Step local adapter behind the existing plugin contract, proven by a render — not by `dryrun`. |
| `turbofit:release-gate` | The tag hook exists as `scripts/release-check` but nothing runs it on a tag; wire it. Rules 2–3 still need a `measured` label or numeric tok/s in `references/fit-lists.json`, which it does not carry — that is the owner's half, and a counting-only checker would be a green line that proves nothing. |

## C. Blocked on a first artifact — 6 rows, nothing to do yet

`kart-racer:item-system` (a playable cup), `ssi:appeal-packet` (a first denial),
`ssi:deadline-watch` (a first deadline row), `resume:interview-prep` (a first live
application), `youtube:weekly-cut` (a manual render), `youtube:broll-library`
(that same render). Each closes the moment its artifact exists; none is a task.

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
