"""Render slices of the real console logs as terminal-style PNGs (username + timestamp in the title bar)."""
import os
import re
from datetime import datetime
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).parent
OUT = BASE / "outputs"
SHOTS = BASE / "screenshots"
SHOTS.mkdir(exist_ok=True)
FONT = ImageFont.truetype(r"C:\Windows\Fonts\consola.ttf", 15)
ANSI = re.compile(r"\x1b\[[0-9;]*m|\[\d+(;\d+)*m")
USER = os.getenv("USERNAME")


def render(src, first, last, name, cmd):
    path = OUT / src
    ts = datetime.fromtimestamp(path.stat().st_mtime).strftime("%Y-%m-%d %H:%M:%S")
    lines = path.read_text(encoding="utf-8").splitlines()[first - 1:last]
    lines = [ANSI.sub("", l).replace("🚀", "").replace("📋", "").replace("🤖", "")
             .replace("✅", "").replace("🔧", "").replace("❌", "") for l in lines]
    head = f"PS C:\\Users\\{USER}\\...\\CrewAI-Placement-Crew> {cmd}      [{USER} | {ts}]"
    lh = 19
    w = 1000
    img = Image.new("RGB", (w, lh * (len(lines) + 3) + 20), (12, 12, 12))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, w, 26], fill=(40, 40, 40))
    d.text((10, 4), f"Windows PowerShell - {USER} - {ts}", font=FONT, fill=(220, 220, 220))
    d.text((10, 34), head, font=FONT, fill=(120, 220, 120))
    for i, l in enumerate(lines):
        d.text((10, 34 + lh * (i + 2)), l, font=FONT, fill=(204, 204, 204))
    img.save(SHOTS / name)
    print(name, len(lines), "lines", ts)


if __name__ == "__main__":
    import sys
    spec = sys.argv[1:]
    # args: src first last name cmd
    render(spec[0], int(spec[1]), int(spec[2]), spec[3], spec[4])
