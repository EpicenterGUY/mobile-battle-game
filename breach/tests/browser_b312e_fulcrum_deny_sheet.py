"""B312e: consecutive frames of Fulcrum S/Q pressed and refused by the unchanged B291 ammo gate (refusal cue at the gun).

Rows: reason x facing x quality; columns: time since the real S (ShiftLeft) press. Last row: an accepted S for scale.
"""
import argparse
from io import BytesIO
from pathlib import Path

from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright

from browser_b290 import start
from browser_quality import serve
from browser_regression import PREPARE, ROOT, aim

TIMES = (30, 90, 160, 260, 380, 520, 700)
ROWS = [("탄약 필요 (0발, 장전 전)", "me.ammo=0", "ShiftLeft"), ("장전 중", "me.ammo=3;reload(me)", "ShiftLeft"),
        ("약실 가득 참 (2변형)", "me.mutations[0]=2", "ShiftLeft"), ("Q 탄약 필요 (0발)", "me.ammo=0;me.ult=100", "KeyQ"),
        ("허용 S (6발, 비교용)", "", "ShiftLeft"), ("허용 S (1발, B312f)", "me.ammo=1", "ShiftLeft")]


def shot(page, width, height):
    box = page.evaluate("""([w,h]) => { const x=(me.x-camX)*scale, y=(me.y-50-camY)*scale; return [x-w/2, y-h/2]; }""",
                        [width, height])
    png = page.screenshot(clip={"x": max(0, box[0]), "y": max(0, box[1]), "width": width, "height": height})
    return Image.open(BytesIO(png)).convert("RGB")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path="/usr/bin/chromium")
        with serve(args.root) as url:
            for width, height, low in ((1280, 800, False), (360, 840, True)):
                page = browser.new_page(viewport={"width": width, "height": height}, device_scale_factor=2)
                start(page, url, 43)
                cw, ch = (400, 170) if width > 400 else (330, 150)
                tiles = []
                for label, setup, key in ROWS:
                    for side in (1, -1):
                        row = []
                        for t in TIMES:
                            page.evaluate(PREPARE, {"id": "fulcrum", "dist": 150, "side": side})
                            page.evaluate("low=>{platforms=[{x:0,y:750,w:W}];reduceMotion=low;me.arrivalAt=-10}", low)
                            aim(page, side, 150)
                            page.wait_for_timeout(120)
                            if setup:
                                page.evaluate(setup)
                            page.keyboard.press(key)
                            page.wait_for_timeout(t)
                            age = page.evaluate("paused=true;(()=>{const f=fx.find(f=>f.owner===me.id&&(f.style==='b312eDenied'||f.style==='b291Cylinder'));return f?Math.round((f.max-f.life)*1000):null})()")
                            page.wait_for_timeout(50)
                            im = shot(page, cw, ch)
                            ImageDraw.Draw(im).text((4, ch - 14), f"cue {age}ms" if age is not None else "cue gone", fill="#ffe08a")
                            row.append(im)
                            page.evaluate("paused=false")
                        tiles.append((f"{label} {'R' if side > 0 else 'L'}", row))
                page.close()
                tw, th = tiles[0][1][0].size
                board = Image.new("RGB", (160 + tw * len(TIMES), 22 + th * len(tiles)), "#10161f")
                d = ImageDraw.Draw(board)
                for j, t in enumerate(TIMES):
                    d.text((160 + j * tw + 6, 5), f"+{t}ms", fill="white")
                for i, (label, row) in enumerate(tiles):
                    d.text((6, 22 + i * th + th // 2 - 6), label.encode("ascii", "replace").decode() if False else label, fill="white")
                    for j, im in enumerate(row):
                        board.paste(im, (160 + j * tw, 22 + i * th))
                name = f"b312e-fulcrum-refusal-{width}{'-low' if low else ''}.jpg"
                board.save(args.out / name, quality=88)
                print("SHEET", name, flush=True)
        browser.close()


if __name__ == "__main__":
    main()
