---
type: run
bot: kart-racer
loop: roster-sync
date: 2026-11-29
by: Klerik
verdict: manual run passed — 1 staging change (turbo-fit display), 2 findings requiring an owner edit, 0 downloads
---

# roster-sync — manual run 2026-11-29

`roster-sync` was `spec` with the queue row reading "arm once the project repo
exists". The repo exists (and was renamed `SouthpawIN/nrcu-kart` →
`SouthpawIN/nous-racers`), so the remaining work was the run itself, not the arm.

**Predicted artifact path:** this file. **Command** (read-only, metadata only):

```bash
python3 bots/kart-racer/.system/roster_sync_check.py --date 2026-11-29
```

**Gate evidence**

| Condition | Result |
|---|---|
| artifact at the predicted path | this file |
| second run byte-identical | sha256 `e6b44e4076481297daf86dc7479dd53f8ff3b6d7d9a844fa867a1537200bc303` on both runs |
| broken input errors instead of a clean result | `--upstream SouthpawIN/does-not-exist-xyz` → exit 2, `gh: Not Found (HTTP 404)`; `--game SouthpawIN/does-not-exist-xyz` → exit 2 |
| cost | zero downloads, zero spend; `gh api` metadata only |

## What the run found

Upstream `123mikeyd/Nous_Research_Cinematic_Universe@e238a480`, 38 canonical
character profiles against 35 roster entries, 0 locked.

1. **One entry is now stale in a way a player would see.** `characters/turbo-fit.md`
   changed upstream on 2026-11-17 (+13/−8): the character's primary name is
   **Sovthpaw**, with *TurboFit / Turbo Fit* demoted to aliases, and the hair is
   specified as "long auburn, amber-brown in tone" (was "Dark Brown").
   `roster.json` (generated 2026-11-08) still reads `"display": "Turbo Fit / Sovthpaw"`.
   Staged change, one line:
   ```diff
   -    "display": "Turbo Fit / Sovthpaw",
   +    "display": "Sovthpaw",
   ```
   `stats`, `weight` and `source_note` still match upstream (Lean/Athletic, build
   hint small) — this is a naming change, not a re-stat. The bot's own rule
   ("credited as sovthpaw") already agrees with upstream.
2. **`artsbro`, `teknium`, `sahil` changed too, prose only** (+8/+6/+6, bio and
   credit sections). No stat, palette or build hint moved, so no roster edit; their
   `bio_hook` values are still accurate.
3. **`123mikeyd` has a canonical profile and no roster entry.** Not invented: he is
   the project's own creator/artist and the loop's stop rule forbids fabricating an
   entry. Decision for Apex/operator — racer, NPC, or deliberately absent.
   `coffeeblender` and `gille` are legitimately covered by the combined
   `gille-and-coffeeblender` entry; no action.
4. **Portraits: 0 of 35 present.** Every `portrait` path
   (`Assets/Data/Roster/Portraits/<slug>.webp`) resolves to no file in the repo —
   the tree holds no image files at all. The loop's "changed art → refresh the
   portrait" clause therefore cannot execute yet, and a build would render 35
   missing avatars. Not a code fault: the art has never been imported.

## Left for the owner (Apex), not Klerik

- Apply the one-line `display` change in `Assets/Data/Roster/roster.json`
  (repo edit — its owner's lane).
- Decide `123mikeyd`'s in-game fate.
- Arm `roster-sync` at `0 8 * * 1` and flip its Loops row `spec` → `live`; filed as
  `kart-racer:roster-sync-arm` in the fleet queue.
- The bot's `repos:` frontmatter still says `SouthpawIN/nrcu-kart`; the repo is
  `SouthpawIN/nous-racers`. Its `## Needs from the operator` also still asks for a
  Unity version that `ProjectSettings/ProjectVersion.txt` already answers
  (`6000.0.32f1`).
