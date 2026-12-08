"""Exact pixel and Canvas-state comparison for extracted B297 contact cues."""
import argparse
import hashlib
import json
from pathlib import Path
from playwright.sync_api import sync_playwright
from browser_b293 import FREEZE_LOOP
from browser_quality import serve
from browser_regression import ROOT
from browser_b296 import collect, assert_equivalent

PROBE = """() => {
 const canvas=document.createElement('canvas');canvas.width=320;canvas.height=240;
 ctx=canvas.getContext('2d');const rows=[];
 function capture(name,visible,draw){
  ctx.reset();ctx.globalAlpha=.65;ctx.translate(3,4);ctx.setLineDash([2,3]);ctx.lineWidth=5;
  const state=()=>JSON.stringify([ctx.globalAlpha,ctx.getLineDash(),ctx.lineWidth,ctx.getTransform().toJSON(),ctx.strokeStyle,ctx.fillStyle]);
  const before=state();draw();
  if(state()!==before)throw Error('Canvas state leak: '+name);
  const pixels=ctx.getImageData(0,0,320,240).data;
  let painted=0;for(let i=3;i<pixels.length;i+=4)if(pixels[i])painted++;
  if(!!painted!==visible)throw Error('visibility: '+name);
  rows.push({name,painted,png:canvas.toDataURL()});
 }
 for(const low of [false,true]){
  reduceMotion=low;visualDensity=low?2:0;
  for(const viewer of [null,0,1]){
   me=viewer===null?null:{team:viewer};
   for(const team of [undefined,0,1])for(const arc of [undefined,.55,Math.PI])for(const z of [.3,1,1.8]){
    scale=z;
    capture('boundary:'+low+':'+viewer+':'+team+':'+arc+':'+z,true,
      ()=>b1832Scope('combat',()=>b88Boundary({x:150,y:110,r:64,angle:.35,arc,team,color:'#d8a6fa'})));
   }
  }
  scale=1;me={team:0};elapsed=20;
  for(let h=0;h<HERO.length;h++)for(const team of [0,1]){
   const s={a:{hero:h,team},x:150,y:110,vx:200,vy:-100,color:'#e2a96b'};
   const visible=![0,2,3,4,5,7,8,9,10,11,12,19,25,47].includes(h);
   capture('shot:'+low+':'+h+':'+team,visible,()=>b1832Scope('shot',()=>b88ProjectileCue(s,s.x,s.y)));
  }
  for(const viewer of [null,0,1])for(const z of [.3,1,1.8])for(const variant of ['fresh','short','long','expired','reflected','pull','prism']){
   me=viewer===null?null:{team:viewer};scale=z;
   const s={a:{hero:17,team:1},vx:100,vy:0,color:'#e2a96b',prism:variant==='prism',reflected:variant==='reflected',pull:variant==='pull'};
   if(variant!=='fresh')B437QA_LAUNCH.set(s,{x:variant==='long'?110:145,y:110,angle:0,at:variant==='expired'?19:20});
   capture('tail:'+low+':'+viewer+':'+z+':'+variant,variant!=='prism',
     ()=>b1832Scope('shot',()=>b88ProjectileCue(s,150,110)));
  }
 }
 return rows;
}"""


def cues(browser, root):
    with serve(root) as url, browser.new_context(service_workers="block") as context:
        page=context.new_page()
        errors=[]
        page.on("pageerror",lambda e:errors.append(str(e)))
        page.add_init_script(FREEZE_LOOP)
        page.goto(url)
        rows=page.evaluate(PROBE)
        assert not errors,errors
        return rows


def offline(browser):
    with serve(ROOT) as url, browser.new_context() as context:
        page=context.new_page()
        errors=[]
        page.on("pageerror",lambda e:errors.append(str(e)))
        page.goto(url)
        page.wait_for_function("""async () => {
          if(!navigator.serviceWorker.controller)return false;
          const keys=await caches.keys();
          for(const key of keys)if((await caches.open(key)).match && await (await caches.open(key)).match(new URL('effects/contact-cues.js',location.href)))return true;
          return false;
        }""")
        context.set_offline(True)
        page.reload()
        page.wait_for_function("typeof contactCueArt!=='undefined' && typeof b88Boundary==='function'")
        assert not errors, errors
        print("Fresh candidate installation: new module cached and available offline. Not an upgrade/version gate.")


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--reference",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path="/usr/bin/chromium")
        old,new=cues(browser,a.reference),cues(browser,ROOT)
        assert len(new)==568,len(new)
        for x,y in zip(old,new,strict=True):
            assert x==y,y["name"]
        print(f"{len(new)} exact cue pixels, visibility and Canvas state samples")
        assert_equivalent(collect(browser,a.reference),collect(browser,ROOT))
        offline(browser)
        browser.close()
    a.out.parent.mkdir(parents=True,exist_ok=True)
    a.out.write_text(json.dumps([{"name":r["name"],"painted":r["painted"],"sha256":hashlib.sha256(r["png"].encode()).hexdigest()} for r in new],indent=2)+"\n")

if __name__=="__main__":
    main()
