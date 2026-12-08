"""Compare legacy storage semantics through the real engine and fresh offline installation."""
import argparse
import json
from pathlib import Path
from playwright.sync_api import sync_playwright
from browser_b293 import FREEZE_LOOP
from browser_quality import serve
from browser_regression import ROOT
from browser_b296 import READ_SAVE

KEYS = ["breach.reduced", "breach.sfx", "breach.lobby.v1", "breach.controls.v1",
        "breach.lab.v1", "breach.net.endpoint"]
LEGACY = {k:k for k in ("a","d","space","s","control","shift","e","q","r","g","f","b","i","x","z","c","v")}
def profile():
    return {
        KEYS[0]:"on", KEYS[1]:"off",
        KEYS[2]:json.dumps(dict(hero="switchback",mode="practice",training="base",target="same",gear="smoke")),
        KEYS[3]:json.dumps(dict(keys=LEGACY,portrait=dict(opacity=77),landscape=dict(opacity=63))),
        KEYS[4]:json.dumps({str(i):dict(level=7,items=[],mutations=[2,1],transcend=True) for i in (0,27,34,39,69)}),
        KEYS[5]:"ws://example.invalid/breach",
    }

INIT = """({seed,deny,keys})=>{
 const store=window.localStorage, get=Storage.prototype.getItem, set=Storage.prototype.setItem;
 if(!sessionStorage.getItem('__storage_probe_seeded')){
  for(const [k,v] of Object.entries(seed))set.call(store,k,v);
  sessionStorage.setItem('__storage_probe_seeded','1');
 }
 const trace=[];
 window.__storageProbe={trace,snapshot:()=>Object.fromEntries(keys.map(k=>[k,get.call(store,k)]))};
 Storage.prototype.getItem=function(k){trace.push(['read',k]);return get.call(this,k);};
 Storage.prototype.setItem=function(k,v){trace.push(['write',k,String(v)]);
   if(deny==='write')throw new DOMException('test quota','QuotaExceededError');
   return set.call(this,k,v);
 };
 if(deny==='access')Object.defineProperty(window,'localStorage',{configurable:true,get(){
   trace.push(['denied']);throw new DOMException('test access','SecurityError');
 }});
}"""
READ = """() => ({
 profile: (%s)(), lab:[0,27,34,39,69].map(i=>labPresets[i]||null),
 touch:controlSettings, endpoint:$('netUrl').value, training:b83Preset,
 arena:$('arena').value, gear:$('gear').value
})""" % READ_SAVE
WRITE = """() => {
 pick(39);deckMode='practice';b83Preset='base';b124wTarget='same';
 saveLobby();bindControl('q','u');controlSettings.portrait.opacity=77;
 const saved=saveControls();
 labHero=39;labDraft=cleanLab({level:10,items:[],mutations:[2,1],transcend:true});
 $('labSave').onclick();
 soundEnabled=true;$('sound').onclick();
 $('motionToggle').onclick();
 return {saved,notice:$('labNotice').textContent,raw:__storageProbe.snapshot()};
}"""

def collect(browser, root):
    rows=[]
    scenarios=[
        ("missing",{},""),
        ("valid-legacy",profile(),""),
        ("malformed",{**profile(),**{k:"{bad" for k in KEYS[2:5]}},""),
        ("null-json",{**profile(),**{k:"null" for k in KEYS[2:5]}},""),
        ("empty",{k:"" for k in KEYS},""),
        ("denied-access",profile(),"access"),
        ("denied-write",profile(),"write"),
    ]
    with serve(root) as url:
        for name,seed,deny in scenarios:
            with browser.new_context(service_workers="block") as context:
                page=context.new_page()
                errors=[]
                page.on("pageerror",lambda error:errors.append(str(error)))
                page.add_init_script(FREEZE_LOOP)
                page.add_init_script("window.qaManualFrames=true")
                page.add_init_script("("+INIT+")("+json.dumps(dict(seed=seed,deny=deny,keys=KEYS))+")")
                page.goto(url+"index.html")
                page.wait_for_function("typeof restoreLobby==='function' && typeof labPresets!=='undefined' && typeof $('labSave').onclick==='function'")
                before=page.evaluate(READ)
                writes=page.evaluate(WRITE)
                trace=page.evaluate("__storageProbe.trace")
                assert not errors,(name,errors)
                if deny:
                    assert writes["saved"] is False and writes["raw"]=={k:seed.get(k) for k in KEYS},(name,writes)
                else:
                    assert writes["saved"] is True,(name,writes)
                page.reload()
                page.wait_for_function("typeof restoreLobby==='function' && typeof $('labSave').onclick==='function'")
                after=page.evaluate(READ)
                raw=page.evaluate("__storageProbe.snapshot()")
                assert raw==writes["raw"],(name,raw,writes)
                assert not errors,(name,errors)
                rows.append(dict(name=name,before=before,writes=writes,trace=trace,after=after,raw=raw))
    return rows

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
               await c.match(new URL('settings/storage.js',location.href)))return true;
          }
          return false;
        }""")
        response=page.goto(doc)
        assert response and response.ok and response.from_service_worker
        page.evaluate("() => { breachStorage.write(breachStorage.keys.sfx,'off'); breachStorage.write(breachStorage.keys.reduced,'on'); }")
        context.set_offline(True)
        for response in [page.goto(doc),page.reload()]:
            assert response and response.ok and response.from_service_worker
        assert page.evaluate("typeof breachStorage!=='undefined' && !soundEnabled && reduceMotion")
        assert not errors,errors

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--reference",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path="/usr/bin/chromium")
        old,new=collect(browser,a.reference),collect(browser,ROOT)
        assert len(old)==len(new)==7
        for x,y in zip(old,new,strict=True):
            assert x==y,(x["name"],x,y)
        a.out.parent.mkdir(parents=True,exist_ok=True)
        a.out.write_text(json.dumps(new,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
        print("7 identical real-engine storage scenarios; original keys, defaults, migrations, writes and failures",flush=True)
        offline(browser)
        browser.close()
    print("Fresh offline storage persistence passed; version upgrade not covered.")

if __name__=="__main__":
    main()
