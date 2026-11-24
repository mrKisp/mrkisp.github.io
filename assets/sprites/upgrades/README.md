# Upgrade icons

Original pixel art by Christopher Hunter, exported without trimming from the matching `.aseprite` files in `ProjectSloppyDungeon/Assets/Asesprite Files/UI/Upgrade Icons`.

Each PNG keeps the original 32 x 32 canvas and transparency. The wallpaper builder combines the PNGs into `../upgrade-icons.gif` in this order:

1. Arcane Focus — `Arcane_focus.aseprite` → `arcane-focus.png`
2. Brute Strength — `Brute_strength.aseprite` → `brute-strength.png`
3. Cruel Strike — `Cruel_strike.aseprite` → `cruel-strike.png`
4. Fleet Foot — `Fleet_Foot.aseprite` → `fleet-foot.png`
5. Greed — `Greed.aseprite` → `greed.png`
6. Keen Eye — `Keen_eye.aseprite` → `keen-eye.png`
7. Long Arm — `Long_arm.aseprite` → `long-arm.png`
8. Mend — `Mend.aseprite` → `mend.png`
9. Pack Bond — `Pack_bond.aseprite` → `pack-bond.png`
10. Sharpened Edge — `Sharpened_edge.aseprite` → `sharpened-edge.png`
11. Steady Aim — `Steady_aim.aseprite` → `steady-aim.png`
12. Studious — `Studious.aseprite` → `studious.png`
13. Swift Hands — `Swift_Hands.aseprite` → `swift-hands.png`
14. Vigour — `Vigour.aseprite` → `vigour.png`

Hold time is 800 ms per icon, set by `UPGRADE_ICON_DURATION_MS` in `scripts/build_sprite_wallpaper.py`. Rebuild the GIF, wallpaper, and still fallback with:

```sh
python3 scripts/build_sprite_wallpaper.py
```
