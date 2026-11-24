# Sloppy Dungeon sprites

Original pixel art by Christopher Hunter, exported from the supplied ProjectSloppyDungeon `Assets/Asesprite Files` folder. Aseprite's batch exporter preserves visible layers, authored frame timing, and transparency. Source `.aseprite` files are unchanged.

## Source exports

| Website asset | Source relative to `Asesprite Files` | Animation |
| --- | --- | --- |
| `slpr.gif` | `Weapons/Merchant/SLPR/SLPR.aseprite` | `Shoot` tag, 7 frames at 100 ms |
| `boomstick.gif` | `Weapons/Merchant/Boomstick/Boomstick.aseprite` | `Shoot` tag, 8 frames at 100 ms |
| `tyrog-plinker.gif` | `Weapons/Grolin Chambers/Tyrog plinker/Tyrog_plinker.aseprite` | `Shoot` tag, 4 frames at 100 ms |
| `pocket-radar.gif` | `Talismans/Merchant/Pocket_radar.aseprite` | All 8 frames at 100 ms |
| `challenger-beamstaff.png` | `Weapons/ChallengerSet/challenger_beamstaff.aseprite` | Single frame |
| `rogue-master-emblem.png` | `Talismans/Merchant/Rogue_master_emblem.aseprite` | Single frame |
| `grolins-putrid-heart.png` | `Talismans/Grolin Chamber/A Grolin's Putrid Heart/Grolin_putrid_heart.aseprite` | Single frame |
| `deep-depths-greatsword.png` | `Weapons/Merchant/Greatsword of the Deep Depths/Greatsword_of_the_deep_depths.png` | Retained still |
| `upgrade-icons.gif` | All 14 unique icons in `UI/Upgrade Icons/*.aseprite` | One icon every 800 ms; 11.2-second loop |
| `merchant.png` | `NPCs/Merchant/Merchant-open-idle.png` | Retained first 32 x 32 frame, trimmed |

The seven requested sprites replace Gambler's Coin, Grolin Barbell, Banana Mag, Slimey Staff, and Four-Leaf Clover in the active wallpaper. The upgrade-icon cycle replaces Navor-ak's tome. The greatsword and merchant remain.

## Upgrade icon cycle

The original 32 x 32 PNG exports are kept in `upgrades/`. The wallpaper builder combines all 14 unique icons in alphabetical order into `upgrade-icons.gif`, holding each for 800 ms. The extra `Long_arm.png` in the source folder is a duplicate export and is not added a second time. See `upgrades/README.md` for the complete list.

The common canvas keeps the icons aligned. GIF transparency clears the previous icon on every change. Soft edges are blended against the wallpaper color before GIF export; original PNG exports retain their full transparency. The first icon is used as the still in the reduced-motion wallpaper.

## Site avatar

`rogue-avatar.gif` comes from the `Idle` tag in `Heroes/Rogue.aseprite` (six authored frames, 600 ms per loop). The export is cropped to the shared visible bounds of the idle frames, giving a 16 x 19 canvas without changing frame alignment. Identical adjacent frames share a longer display duration in the GIF.

The header and hero use the Rogue as Christopher's pixel avatar. `rogue-avatar.png` is the matching still for reduced-motion settings. Both browser icons (`../favicon.svg` and `../favicon.png`) use that same pose at an integer scale. The header displays it at 2x scale for crisp pixels.

## Updating animations

No manual sprite-sheet or PNG export is needed: the `.aseprite` files can be exported directly. For example, using Aseprite's CLI:

```sh
aseprite -b --noinapp path/to/SLPR.aseprite --tag Shoot --trim --save-as assets/sprites/slpr.gif
```

For Pocket Radar, omit `--tag Shoot` to include its whole timeline. For single-frame sprites, use a `.png` output name. Trim the whole animation together so recoil and effects stay aligned between frames.

After updating the exports, rebuild the wallpaper from the repository root (requires Python and Pillow):

```sh
python3 scripts/build_sprite_wallpaper.py
```

The builder creates:

- `../background-sprites.gif`: all ten placements on a repeating wallpaper. The weapon and radar GIFs retain their authored speeds, and all 14 upgrade icons appear once per 11.2-second wallpaper loop.
- `../background-sprites.svg`: an embedded still version for visitors who prefer reduced motion.
- A matching `.png` poster for each GIF, also used by the reduced-motion versions of the hero's decorative sprites.

The layout is defined by `PLACEMENTS` in `scripts/build_sprite_wallpaper.py`. Each sprite is rendered at an integer scale with crisp pixels. A shared wallpaper GIF palette prevents color flicker.

Export options: [Aseprite CLI documentation](https://aseprite.org/docs/cli/).
