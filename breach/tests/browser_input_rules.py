"""Compare extracted input rules in actual Chromium engine and offline cache."""
import argparse
import json
from pathlib import Path
from playwright.sync_api import sync_playwright
from browser_quality import serve
from browser_regression import ROOT

PROBE = """() => {
 const keys = [{code:'Space',key:' '},{code:'KeyA',key:'ф'},{code:'Digit9',key:'('},{code:'ArrowLeft',key:'ArrowLeft'},{key:'Shift'},{},{code:'Numpad1',key:'1'},{code:'KeyZ',key:'Y'}];
 const boxes = [[{left:0,right:50,top:0,bottom:50},{left:65,right:115,top:0,bottom:50}],
 [{left:65,right:115,top:0,bottom:50},{left:0,right:50,top:0,bottom:50}],
 [{left:0,right:50,top:0,bottom:50},{left:65,right:115,top:70,bottom:120}]];
 const directions=[];
 for(const [l,r] of boxes)for(const x of [-15,0,25,50,55,57.5,60,65,90,115,130])for(const y of [-15,10,40,65,90])for(const prev of [null,'a','d'])directions.push(b66MoveDirection(x,y,l,r,prev));
 return {physical:keys.map(physicalKey),repeat:[false,true].flatMap(r=>[false,true].map(h=>b126eAcceptKey(r,h))),resume:[[],[true],[false],[true,true],[true,false],[1]].map(b126eCanResume),resize:[[100,200],[101,200],[100,201]].map(([w,h])=>b66h4ResizeChanged({w:100,h:200},w,h)),directions};
}"""

def probe(browser, root):
    with serve(root) as url, browser.new_context(service_workers="block") as context:
        page=context.new_page()
        errors=[]
        page.on("pageerror",lambda error:errors.append(str(error)))
        page.goto(url+"index.html")
        page.wait_for_function("typeof setupControls==='function' && typeof b66MoveDirection==='function'")
        result=page.evaluate(PROBE)
        assert result["physical"][:3]==["space","a","9"]
        assert len(result["directions"])==495
        assert not errors,errors
        return result

def offline(browser):
    with serve(ROOT) as url,browser.new_context() as context:
        page=context.new_page()
        errors=[]
        page.on("pageerror",lambda e:errors.append(str(e)))
        doc=url+"index.html"
        page.goto(doc)
        page.wait_for_function("""async () => {
          const r=await navigator.serviceWorker.ready;
          if(!r.active||!navigator.serviceWorker.controller)return false;
          for(const k of await caches.keys()){
            const c=await caches.open(k);
            if(await c.match(new URL('index.html',location.href)) &&
               await c.match(new URL('input/rules.js',location.href)))return true;
          }
          return false;
        }""")
        response=page.goto(doc)
        assert response and response.ok and response.from_service_worker
        context.set_offline(True)
        response=page.reload()
        assert response and response.ok and response.from_service_worker
        assert page.evaluate(PROBE)["physical"][:3]==["space","a","9"]
        assert not errors,errors

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--reference",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path="/usr/bin/chromium")
        old,new=probe(browser,a.reference),probe(browser,ROOT)
        assert old==new,"input rule behavior differs"
        offline(browser)
        browser.close()
    a.out.write_text(json.dumps(new,ensure_ascii=False)+"\n",encoding="utf-8")
    print("516 rule outputs identical; fresh offline load passed. Event ownership and installed-version migration are separate.")

if __name__=="__main__":
    main()
