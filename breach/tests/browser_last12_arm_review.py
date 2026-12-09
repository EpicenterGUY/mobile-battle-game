"""B306 user feedback: capture all final twelve actual lobby portraits and combat arms.

Diagnostic, not a visual approval. Preserve current game and roster.
"""
import argparse
from base64 import b64decode
import json
import math
from pathlib import Path
from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright
from browser_quality import RENDER_POSES, serve
from browser_regression import ROOT, OBSERVE, PREPARE
from browser_b293 import FREEZE_LOOP
from browser_b299 import live_input
import browser_stop_review as review

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root",type=Path,default=ROOT)
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--actions", action="store_true", help="Include 32 rendered action poses per hero and live input on PC/Fold")
    p.add_argument("--actions-only", action="store_true", help="Reuse existing portrait and stop reports, capture action poses and live input only")
    args=p.parse_args()
    root=args.root.resolve()
    roster=[h for _,h in json.loads((root/"breach/standards/roster-order.json").read_text())["order"]]
    assert len(roster)==70 and roster[58]=="shigure" and roster[-1]=="glyph"
    args.out.mkdir(parents=True,exist_ok=True)
    results=[]
    with serve(root) as url,sync_playwright() as pw,pw.chromium.launch(executable_path="/usr/bin/chromium") as browser:
        for label,width,height in (("pc",1280,800),("fold-cover",411,900)):
            if args.actions_only and label!="pc":
                continue
            with browser.new_context(viewport={"width":width,"height":height},service_workers="block",
                                     is_mobile=label!="pc",has_touch=label!="pc") as context:
                page=context.new_page()
                page.add_init_script(FREEZE_LOOP)
                sheet=Image.new("RGB",(4*320,3*245),"#14232d")
                draw=ImageDraw.Draw(sheet)
                for i,hero in enumerate(roster[58:],58):
                    page.goto(url)
                    page.locator("#btEnter").click()
                    page.locator(f"[data-hero='{i}']").click()
                    name=f"{i+1:02}-{hero}-{label}"
                    if not args.actions_only:
                        portrait=page.locator("#liveHeroPortrait")
                        portrait.scroll_into_view_if_needed()
                        page.wait_for_timeout(180)
                        portrait.screenshot(path=args.out/(name+"-portrait.png"))
                        with Image.open(args.out/(name+"-portrait.png")) as img:
                            im=img.convert("RGB")
                            im.thumbnail((310,211))
                            x=(i-58)%4*320;y=(i-58)//4*245
                            sheet.paste(im,(x+(320-im.width)//2,y+25))
                            draw.text((x+8,y+5),f"{i+1:02} {hero}",fill="white")
                    if label!="pc":continue
                    page.locator("#toDeployment").click()
                    page.locator("[data-mode=practice]").click()
                    page.locator("#b83Preset").select_option("base")
                    page.locator("#start").click()
                    page.wait_for_function("i=>running&&mode==='practice'&&me?.hero===i",arg=i)
                    page.evaluate(OBSERVE)
                    page.evaluate("window.qaManualFrames=true")
                    if args.actions or args.actions_only:
                        poses=page.evaluate(RENDER_POSES,dict(prepare=PREPARE,hero=i,columnCount=8))
                        if not poses["limbs"] or any(not all(math.isfinite(v) for v in limb[1:]) for limb in poses["limbs"]):
                            raise RuntimeError(f"{hero}: invalid action pose")
                        (args.out/(name+"-actions.png")).write_bytes(b64decode(poses["data"]))
                    if args.actions_only:
                        continue
                    for side in (1,-1):
                        data=page.evaluate(review.RUN,dict(prepare=PREPARE,id=hero,side=side,reduced=False))
                        case=review.summarize(data,args.out)
                        assert not case["invalid"],hero
                        # Absolute angles/lengths, not merely consecutive movement deltas.
                        poses=[]
                        for row in case["rows"][40:60]:
                            for arm in row["arms"]:
                                a,b,c=(arm[k] for k in ("shoulder","elbow","hand"))
                                u=[a[j]-b[j] for j in range(2)];v=[c[j]-b[j] for j in range(2)]
                                norm=math.hypot(*u)*math.hypot(*v)
                                angle=math.degrees(math.acos(max(-1,min(1,sum(x*y for x,y in zip(u,v))/norm)))) if norm>1e-9 else None
                                poses.append(dict(n=row["n"],support=arm["support"],angle=angle,upper=arm["upper"],lower=arm["lower"],shoulder=a,elbow=b,hand=c))
                        results.append(dict(id=hero,side=side,poses=poses,missing=case["missing"],grip_flags=case["grip_review"],sheet=case["sheet"]))
                if not args.actions_only:
                    sheet.save(args.out/(label+"-last12-contact-sheet.png"))
        if (args.actions or args.actions_only) and root==ROOT:
            live_input(browser,args.out,tuple(enumerate(roster[58:],58)))
    if args.actions_only:
        print("384 action poses across twelve late heroes",flush=True)
        return
    assert len(results)==24
    (args.out/"arm-poses.json").write_text(json.dumps(dict(cases=results,limits="Lobby visual evidence plus combat base form absolute projected geometry. No visual quality approval."),indent=2,allow_nan=False))
    print("24 lobby portraits and 24 combat paths; visual approval pending",flush=True)

if __name__=="__main__":
    main()
