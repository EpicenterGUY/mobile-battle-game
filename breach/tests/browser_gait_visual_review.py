"""Compare remaining retreat-gait candidates using actual Canvas and matched physics.
This produces review evidence, not an automatic visual quality approval.
"""
import argparse
import json
from base64 import b64decode
from io import BytesIO
from pathlib import Path

from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright

from browser_gait_roster import TRACK, classify
from browser_b293 import FREEZE_LOOP
from browser_quality import serve
from browser_regression import OBSERVE, PREPARE, ROOT, select_hero

TARGETS = ("anchor", "ballast", "banneret", "cairn", "graven", "rampart", "tecton")
# Preserve the exact screening physics and collect Canvas frames after drawing.
TOKEN = "facing:a.face,retreat:a.retreatPose,legs:feet"
assert TRACK.count(TOKEN) == 1
CAPTURE = TRACK.replace(TOKEN, TOKEN + ",image:frame%3===2?canvas.toDataURL('image/png').split(',')[1]:null")


def run(browser, root, heroes):
    cases = {}
    with serve(root) as url, browser.new_context(viewport={"width":1280,"height":800}) as context:
        page = context.new_page()
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.add_init_script(FREEZE_LOOP)
        page.goto(url)
        select_hero(page,39)
        page.evaluate(OBSERVE)
        page.evaluate("window.qaManualFrames=true")
        assert set(heroes) <= set(page.evaluate("HERO.map(h=>h.id)"))
        for hero in heroes:
            for fixed in (True, False):
                for direction in (1,-1):
                    args = {"prepare":PREPARE,"id":hero,"dir":direction,
                            "back":True,"fixed":fixed,"burst":False}
                    rows = page.evaluate(CAPTURE,args)
                    result = classify(rows,direction,fixed,True)
                    frames = [r["image"] for r in rows if r["image"]]
                    assert len(rows)==120 and len(frames)==40,(hero,len(rows),len(frames))
                    assert result["status"] in ("screen-pass","review-candidate"),(hero,result)
                    cases[(hero,fixed,direction)] = (result,frames)
                    assert not errors, errors
            print("captured",hero,flush=True)
    return cases


def image(encoded,crop):
    im = Image.open(BytesIO(b64decode(encoded))).convert("RGBA")
    bg = Image.new("RGBA",im.size,"#1b2938")
    bg.alpha_composite(im)
    im = bg.convert("RGB")
    if crop:
        # drawActor has its foot origin at (120,140) on the scratch canvas.
        im = im.crop((65,85,175,155))
    return im.resize((im.width*2,im.height*2),Image.Resampling.NEAREST)


def compare_gif(before,after,path,crop):
    result=[]
    for i,(a,b) in enumerate(zip(before,after,strict=True)):
        left,right=image(a,crop),image(b,crop)
        w,h=left.size
        board=Image.new("RGB",(w*2,h+24),"#182533")
        board.paste(left,(0,24));board.paste(right,(w,24))
        draw=ImageDraw.Draw(board)
        draw.text((6,5),f"B296 baseline | {i:02}",fill="white")
        draw.text((w+6,5),f"Retreat trial | {i:02}",fill="white")
        result.append(board)
    result[0].save(path,save_all=True,append_images=result[1:],duration=100,loop=0)
    result[10].save(path.with_suffix(".png"))


def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--reference",type=Path,required=True)
    cli.add_argument("--out",type=Path,required=True)
    cli.add_argument("--hero",action="append",help="override the seven historical review targets")
    args=cli.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    heroes=tuple(dict.fromkeys(args.hero)) if args.hero else TARGETS
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path="/usr/bin/chromium")
        try:
            old=run(browser,args.reference,heroes)
            new=run(browser,ROOT,heroes)
        finally:
            browser.close()
    assert old.keys()==new.keys() and len(new)==4*len(heroes)
    report=[]
    for (hero,fixed,direction),(metrics,frames) in new.items():
        baseline,old_frames=old[(hero,fixed,direction)]
        name=f"{hero}-{'220' if fixed else 'native'}-{'right' if direction==1 else 'left'}"
        for crop in (False,True):
            compare_gif(old_frames,frames,args.out/f"{name}-{'legs' if crop else 'full'}.gif",crop)
        report.append({"hero":hero,"fixed":fixed,"direction":direction,
                       "before":baseline,"after":metrics})
    (args.out/"comparison.json").write_text(json.dumps(report,indent=2)+"\n")
    print(f"Captured {len(new)} matched retreat cases; visual review remains required",flush=True)


if __name__=="__main__":
    main()
