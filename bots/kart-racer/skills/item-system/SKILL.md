---
name: item-system
description: Define and gate kart items as data, none undodgeable.
version: 1.0.0
author: Apex
license: MIT
metadata:
  hermes:
    tags: [unity, kart, items, game-design, data]
---

# Item system

Three items minimum with readable counterplay, and no item a target cannot
answer. The mechanics are data; the fiction is not this skill's to invent.

## The gap this skill closes

`Assets/Scripts/Items/ItemBox.cs` already returns the contract and nothing
defines it:

```csharp
public ItemDefinition[] table;                  // ItemBox.cs:13
public ItemDefinition Take();                   // ItemBox.cs:27
```

There is no `ItemDefinition.cs` in `Assets/Scripts/Items/` (only `ItemBox.cs`),
and `tools/check_project.py` does not require one, so its structural check passes
on a project that cannot compile. Step 1 of this procedure is that file; the field
list below is what it must carry, and it is the same field list
`scripts/item_check.py` validates in JSON.

## Procedure

1. **`ItemDefinition`** — a `ScriptableObject` with `[CreateAssetMenu]`, one field
   per row of the table below. `id` is the asset name and the only identifier used
   in code; `label` is display only.
2. **Author the table as JSON first** (`examples/items.example.json`), validate it
   with `scripts/item_check.py`, and only then create the assets. A table that
   fails the checker does not get imported into Unity.
3. **Draw rules** — `ItemBox.Take()` rolls uniformly over `table` today. Replace
   it with the roll block: filter by the kart's race position, weight, then reject
   the kart's last item so two boxes in a row cannot repeat. A uniform table is
   how a leader draws a homing projectile on lap 1.
4. **Archetypes, minimum one each** — `boost` (self, tempo), `projectile`
   (forward or ahead, denies a pass), `trap` (behind, punishes a line). Three
   archetypes is the floor from the mission, not a target.
5. **Wire the handler** per item: `targeting` picks the targets, `travel` picks
   the motion, `hit_response` picks what the hit does, `duration_s` and
   `cooldown_s` bound it. No item may read another item's state directly.
6. **Counterplay is a field, not a hope** — every item that can touch another
   kart names at least one dodge a *target* can perform (`swerve`, `hop`,
   `brake`, `block`, `drop-behind`). `hold-the-line`, `stay-inside` and
   `take-the-outside` are line advice, not dodges; an item carrying only those is
   undodgeable and the checker refuses it. A `self` boost with `hit_response:
   none` has no target to dodge, so it lists line advice and is not held to a
   dodge it could never be answered with.
7. **Prove it in play** before the table ships: eight karts, one lap, each item
   drawn at least once by an AI, and the answer performed deliberately — swerve a
   `lance`, hop a `slick`, block a `seeker`. A hit you cannot avoid is a bug even
   when the numbers look tuned.

## The contract (`nrcu-items/v1`)

| Field | Values | Meaning |
|---|---|---|
| `id` | unique string | asset name, code identifier |
| `label` | string | display only, never matched in code |
| `archetype` | `boost` \| `projectile` \| `trap` | the counterplay class |
| `targeting` | `self` \| `forward` \| `nearest-ahead` \| `nearest-behind` \| `all` | who is affected |
| `travel` | `instant` \| `projectile` \| `ground` \| `homing` | how it reaches them |
| `hit_response` | `none` \| `slow` \| `spin` \| `stall` \| `boost-denied` | what a hit does |
| `duration_s` | number ≥ 0 | effect length; 0 for instantaneous |
| `cooldown_s` | number ≥ 0 | per-kart lockout; must be > 0 unless self+none |
| `counterplay` | non-empty list | the dodges a target can perform |
| `roll` | `{min_position, max_position, weight}` | draw rules, positions 1–8 |

## Refusals (exit codes)

`0` valid · `2` usage · `3` file missing · `4` contract violation (empty
counterplay, homing with no swerve/hop/block, unknown vocabulary, duplicate id,
impossible roll range, no item legal at position 1) · `5` coverage (under three
items or an archetype missing) · `6` banned name.

Exit `6` is the hold point, enforced rather than remembered: no Nintendo asset,
character or music name. The checker matches whole tokens against a fixed list
(`mushroom`, `shell`, `banana`, `star`, `feather`, `thunder`, `blooper`, `boo`,
`bobomb`, `chomp`, `bulletbill`, `superclover`, `fireflower`) in `id` and
`label`.

## Proof

```bash
python3 bots/kart-racer/skills/item-system/scripts/item_check.py \
    bots/kart-racer/skills/item-system/examples/items.example.json
# OK items=4 boost=1 projectile=2 trap=1
# table_sha256=<stable across runs>

pytest -q bots/kart-racer/tests/test_item_check.py
```

The example table is four items with one of each archetype and one item legal at
position 1, so a race leader always draws something and the back of the field
draws tempo. It is synthetic: it claims no NRCU lore, and no item is named after
a character's signature item — a profile's signature item is a fact about that
character, not an ItemDefinition.

## Anti-patterns

- **A uniform draw table.** Position-blind rolls make the front of the field
  faster and the back slower; weight by position or the race is decided at turn 1.
- **Counterplay written in the description.** If the dodge is not a field a
  checker can read, nobody verifies it after the first balance pass.
- **Inventing items from character props.** The roster audit forbids invented
  accessories, and a signature item turned into a kart item is exactly that. Item
  fiction is the owner's call; this skill ships mechanics and ids.
- **Shipping an undodgeable item "because it is rare".** Rarity is not
  counterplay, and a 1-in-8 draw is still the race.
- **Balancing before the drift feels right.** Items amplify handling; tune the
  kart first.
