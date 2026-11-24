"""Build the animated wallpaper and a still version from exported sprite assets.

Requires Pillow. Run from any directory with:
    python3 scripts/build_sprite_wallpaper.py
"""

from base64 import b64encode
from functools import reduce
from math import gcd, lcm
from pathlib import Path

from PIL import Image, ImageDraw, ImageSequence


ASSETS = Path(__file__).resolve().parents[1] / "assets"
SIZE = (360, 840)
BACKGROUND = (37, 36, 90)
GRID = (45, 44, 102)
STARS = (111, 105, 160)
DOTS = (83, 82, 129)
UPGRADE_ICON_DURATION_MS = 800
# Keep each animation on one fixed canvas, including recoil, smoke, and radar sweeps.
PLACEMENTS = [
    ("slpr.gif", 10, 34, 2),
    ("challenger-beamstaff.png", 138, 110, 2),
    ("pocket-radar.gif", 28, 193, 2),
    ("boomstick.gif", 125, 270, 2),
    ("deep-depths-greatsword.png", 24, 357, 2),
    ("rogue-master-emblem.png", 144, 434, 2),
    ("tyrog-plinker.gif", 16, 515, 2),
    ("upgrade-icons.gif", 134, 589, 2),
    ("grolins-putrid-heart.png", 28, 679, 3),
    ("merchant.png", 144, 746, 2),
]
CROSSES = [(104, 20), (291, 162), (104, 326), (250, 582), (89, 790)]
POINTS = [(258, 74), (18, 275), (329, 409), (306, 726)]


def build_upgrade_icons():
    """Cycle through each distinct exported upgrade icon on its original canvas."""
    paths = sorted((ASSETS / "sprites" / "upgrades").glob("*.png"))
    if not paths:
        raise ValueError("No exported upgrade icons found")
    frames = []
    for path in paths:
        with Image.open(path) as image:
            icon = image.convert("RGBA")
        if icon.size != (32, 32):
            raise ValueError(f"Upgrade icon must use a 32 x 32 canvas: {path.name}")
        # GIF has binary transparency. Blend soft edges against the wallpaper color
        # before encoding, keeping empty pixels transparent and soft artwork intact.
        frame = Image.new("RGBA", icon.size, BACKGROUND + (255,))
        frame.alpha_composite(icon)
        frame.putalpha(icon.getchannel("A").point(lambda a: 255 if a else 0))
        frames.append(frame)
    target = ASSETS / "sprites" / "upgrade-icons.gif"
    frames[0].save(target, save_all=True, append_images=frames[1:],
                   duration=UPGRADE_ICON_DURATION_MS, loop=0, disposal=2, optimize=False)
    print(f"Built {target.name}: {len(frames)} icons, {UPGRADE_ICON_DURATION_MS} ms each")


def load_sprite(filename):
    with Image.open(ASSETS / "sprites" / filename) as image:
        frames, durations = [], []
        for frame in ImageSequence.Iterator(image):
            frames.append(frame.convert("RGBA"))
            durations.append(frame.info.get("duration", 100))
    # GIF posters share the animation's canvas so reduced motion never shifts artwork.
    if len(frames) > 1:
        frames[0].save(ASSETS / "sprites" / Path(filename).with_suffix(".png"))
    return frames, durations


def main():
    build_upgrade_icons()
    width, height = SIZE
    base = Image.new("RGB", SIZE, BACKGROUND)
    draw = ImageDraw.Draw(base)
    paths = []
    for x in range(0, width + 1, 90):
        draw.line((x, 0, x, height), fill=GRID)
        paths.append(f"M{x} 0V{height}")
    for y in range(0, height + 1, 80):
        draw.line((0, y, width, y), fill=GRID)
        paths.append(f"M0 {y}H{width}")
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        f'<rect width="{width}" height="{height}" fill="rgb{BACKGROUND}"/>',
        f'<path d="{"".join(paths)}" fill="none" stroke="rgb{GRID}"/>',
    ]
    for x, y in CROSSES:
        draw.line((x - 3, y, x + 3, y), fill=STARS)
        draw.line((x, y - 3, x, y + 3), fill=STARS)
        svg.append(f'<path d="M{x-3} {y}h6M{x} {y-3}v6" stroke="rgb{STARS}"/>')
    for x, y in POINTS:
        draw.ellipse((x - 1, y - 1, x + 1, y + 1), fill=DOTS)
        svg.append(f'<circle cx="{x}" cy="{y}" r="1" fill="rgb{DOTS}"/>')

    sprites = []
    cycles, ticks = [], []
    svg.append('<g opacity=".8" style="image-rendering:pixelated">')
    for filename, x, y, scale in PLACEMENTS:
        frames, durations = load_sprite(filename)
        w, h = frames[0].size
        assert x + w * scale <= width and y + h * scale <= height, filename
        scaled = []
        for frame in frames:
            frame = frame.resize((w * scale, h * scale), Image.Resampling.NEAREST)
            frame.putalpha(frame.getchannel("A").point(lambda a: round(a * 0.8)))
            scaled.append(frame)
        sprites.append((scaled, durations, x, y))
        if len(frames) > 1:
            cycles.append(sum(durations))
            ticks.extend(durations)
        poster = ASSETS / "sprites" / Path(filename).with_suffix(".png")
        data = b64encode(poster.read_bytes()).decode("ascii")
        svg.append(f'<image x="{x}" y="{y}" width="{w*scale}" height="{h*scale}" href="data:image/png;base64,{data}"/>')
    svg.extend(["</g>", "</svg>"])
    (ASSETS / "background-sprites.svg").write_text("\n".join(svg) + "\n")

    tick = reduce(gcd, ticks)
    cycle = lcm(*cycles)
    wallpaper = []
    colors = set()
    for time in range(0, cycle, tick):
        tile = base.copy()
        for frames, durations, x, y in sprites:
            elapsed = time % sum(durations)
            index = 0
            while elapsed >= durations[index]:
                elapsed -= durations[index]
                index += 1
            tile.paste(frames[index], (x, y), frames[index])
        colors.update(color for _, color in tile.getcolors(width * height))
        wallpaper.append(tile)

    # Use one palette for the entire loop to avoid flickering colors between frames.
    sample = Image.new("RGB", (len(colors), 1))
    sample.putdata(sorted(colors))
    palette = sample.quantize(colors=252, dither=Image.Dither.NONE)
    palette.putpalette(palette.getpalette()[:252 * 3] + list(BACKGROUND + GRID + STARS + DOTS))
    wallpaper = [frame.quantize(palette=palette, dither=Image.Dither.NONE) for frame in wallpaper]
    target = ASSETS / "background-sprites.gif"
    wallpaper[0].save(target, save_all=True, append_images=wallpaper[1:], duration=tick,
                      loop=0, disposal=1, optimize=True)
    print(f"Built {target.name}: {len(wallpaper)} frames, {cycle} ms loop, {target.stat().st_size:,} bytes")


if __name__ == "__main__":
    main()
