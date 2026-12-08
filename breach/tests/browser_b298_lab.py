"""Motion study controls, real-engine ticks and same-origin offline boot."""

import argparse
from pathlib import Path

from playwright.sync_api import sync_playwright

from browser_b296 import upgrade
from browser_quality import serve
from browser_regression import ROOT


def position(page,tick):
    page.locator("#frame").evaluate(
        "(slider,tick)=>{slider.value=tick;slider.dispatchEvent(new Event('input',{bubbles:true}));}",tick
    )
    assert page.locator("#stage output").evaluate_all(
        "(outputs,tick)=>outputs.every(el=>el.dataset.frame===String(tick))",tick
    )


def exercise(browser,out):
    with serve(ROOT) as url:
        for label,width,height in (("pc",1280,800),("fold-cover",360,840),("fold-inner",656,728)):
            mobile=label!="pc"
            with browser.new_context(viewport={"width":width,"height":height},is_mobile=mobile,has_touch=mobile) as context:
                page=context.new_page()
                errors=[]
                page.on("pageerror",lambda error:errors.append(str(error)))
                page.goto(url)
                page.wait_for_function("navigator.serviceWorker.controller!==null")
                before=page.evaluate("JSON.stringify({...localStorage})")
                page.goto(url+"motion-lab.html")
                page.locator("#settings:not([disabled])").wait_for()
                assert page.locator("#stage select option").count()==140
                assert page.locator("#stage canvas").count()==2
                p,q=page.locator("#stage article").all()
                assert p.locator("output").get_attribute("data-armor")=="true"
                assert q.locator("output").get_attribute("data-armor")=="false"
                page.locator("#speed").select_option("fixed")
                page.locator("#guides").check()
                position(page,185)
                a=p.locator("output").inner_text()
                pixels=p.locator("canvas").evaluate("(c)=>c.toDataURL()")
                assert "−" in a or "-" in a
                assert "220.0" in a
                if out:
                    page.screenshot(path=out/f"motion-{label}.png",full_page=True)
                page.locator("#next").click()
                assert p.locator("output").get_attribute("data-frame")=="186"
                page.locator("#back").click()
                assert p.locator("output").inner_text()==a
                assert p.locator("canvas").evaluate("(c)=>c.toDataURL()")==pixels
                page.locator("#scenario").select_option("turn")
                position(page,340)
                assert "좌향" in q.locator("output").inner_text()
                page.locator("#scenario").select_option("jump")
                q.locator("select").select_option("trigon")
                page.locator("#low").check()
                position(page,112)
                assert "공중" in q.locator("output").inner_text()
                position(page,320)
                assert "접지" in q.locator("output").inner_text()
                assert page.evaluate("document.documentElement.scrollWidth===innerWidth")
                page.locator("#play").click()
                page.wait_for_function("Number(document.querySelector('#frame').value)>320")
                page.locator("#play").click()
                assert page.evaluate("JSON.stringify({...localStorage})")==before
                assert not errors,errors
                if label=="fold-cover":
                    context.set_offline(True)
                    page.reload()
                    page.locator("#settings:not([disabled])").wait_for()
                    position(page,180)
                    assert "속도 -" in page.locator("#stage output").last.inner_text()
                assert not errors,errors
                print(f"{label}: two real engines, seek/rewind, turn, jump and storage",flush=True)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reference",type=Path,help="B297.1 checkout for the update test")
    parser.add_argument("--out",type=Path)
    args=parser.parse_args()
    if args.out:
        args.out.mkdir(parents=True,exist_ok=True)
    with sync_playwright() as playwright:
        browser=playwright.chromium.launch(executable_path="/usr/bin/chromium")
        exercise(browser,args.out)
        if args.reference:
            upgrade(browser,args.reference.resolve(),previous=("B297.1","breach-offline-v297.1-b297.1"),
                    target=("B298","breach-offline-v298-b298"),
                    resources=("effects/contact-cues.js","motion-lab.html","motion-lab.js","ui/release-notes.js"))
        browser.close()


if __name__=="__main__":
    main()
