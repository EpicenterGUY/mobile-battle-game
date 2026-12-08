"""Compare actual engine tone entry point with instrumented Web Audio calls."""
import argparse
import json
from pathlib import Path
from playwright.sync_api import sync_playwright
from browser_b293 import FREEZE_LOOP
from browser_quality import serve
from browser_regression import ROOT

PROBE = """() => {
 const results=[];
 function scenario(name,{enabled=true,state='running',count=0,fail='',missing=false,args=[],repeat=1,endings=true}={}){
  const trace=[],nodes=[];
  const event=(kind,...values)=>{trace.push([kind,...values]);if(fail===kind)throw Error(kind);};
  const gain={gain:{setValueAtTime:(...a)=>event('gain.set',...a),
    exponentialRampToValueAtTime:(...a)=>event('gain.ramp',...a)},
    connect:()=>event('gain.connect'),disconnect:()=>event('gain.disconnect')};
  const fake={state,currentTime:10.25,
    createOscillator(){event('osc.create');const osc={
      set type(v){event('osc.type',v);},
      frequency:{setValueAtTime:(...a)=>event('freq.set',...a),
        exponentialRampToValueAtTime:(...a)=>event('freq.ramp',...a)},
      connect:()=>event('osc.connect'),start:(...a)=>event('osc.start',...a),
      stop:(...a)=>event('osc.stop',...a),disconnect:()=>event('osc.disconnect'),
      set onended(fn){event('osc.onended');this.finish=fn;}
    };nodes.push(osc);return osc;},
    createGain(){event('gain.create');return gain;}};
  soundEnabled=enabled;audio=missing?null:fake;sfxGain={};activeVoices=count;
  for(let i=0;i<repeat;i++)tone(...args);
  const afterStart=activeVoices;
  if(endings)for(const osc of nodes)if(osc.finish)osc.finish();
  results.push({name,trace,afterStart,afterEnd:activeVoices});
 }
 const standard=[440,220,.2,.1];
 scenario('defaults',{args:standard});
 for(const type of ['sine','triangle','square','sawtooth'])
  for(const delay of [0,.04,.25])for(const [freq,end,dur,vol] of [[880,10,.08,0],[120,420,.35,.2]])
   scenario(type+':'+delay+':'+freq,{args:[freq,end,dur,vol,type,delay]});
 scenario('disabled',{enabled:false,args:standard});
 scenario('no-context',{missing:true,args:standard});
 scenario('suspended',{state:'suspended',args:standard});
 scenario('closed',{state:'closed',args:standard});
 scenario('voice-limit',{count:20,args:standard});
 scenario('voice-near-limit',{count:19,repeat:3,args:standard});
 scenario('voice-cap',{repeat:25,args:standard});
 for(const fail of ['osc.create','gain.create','osc.type','freq.set','freq.ramp','gain.set','gain.ramp','osc.connect','gain.connect','osc.start','osc.stop','osc.onended'])
  scenario('failure:'+fail,{fail,args:standard,endings:false});
 const byName=Object.fromEntries(results.map(x=>[x.name,x]));
 for(const name of ['disabled','no-context','suspended','closed','voice-limit'])
  if(byName[name].trace.length)throw Error('audio gate: '+name);
 if(byName['voice-cap'].afterStart!==20||byName['voice-cap'].afterEnd!==0||
    byName['voice-near-limit'].afterStart!==20||byName['voice-near-limit'].afterEnd!==19)
  throw Error('voice accounting');
 if(byName.defaults.afterStart!==1||byName.defaults.afterEnd!==0)throw Error('voice lifecycle');
 return results;
}"""

def collect(browser, root):
    with serve(root) as url, browser.new_context(service_workers="block") as context:
        page = context.new_page()
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.add_init_script(FREEZE_LOOP)
        page.goto(url)
        rows = page.evaluate(PROBE)
        assert not errors, errors
        return rows

def offline(browser):
    with serve(ROOT) as url, browser.new_context() as context:
        page = context.new_page()
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        # Use the canonical document URL, not the directory alias.
        document = url + "index.html"
        response = page.goto(document)
        assert response and response.ok, "online document unavailable"
        page.wait_for_function("""async () => {
          const registration=await navigator.serviceWorker.ready;
          if(!registration.active||!navigator.serviceWorker.controller)return false;
          const root=new URL('./',location.href);
          for(const key of await caches.keys()){
            const cache=await caches.open(key);
            if(await cache.match(new URL('index.html',root)) &&
               await cache.match(new URL('audio/tone-scheduler.js',root)))return true;
          }
          return false;
        }""")
        # Confirm the worker controls a completed navigation before losing network.
        response = page.goto(document)
        assert response and response.ok and response.from_service_worker, "document not served by active worker"
        context.set_offline(True)
        response = page.goto(document)
        assert response and response.ok and response.from_service_worker, "offline document not served by worker"
        page.wait_for_function("typeof breachToneArt!=='undefined' && typeof tone==='function'")
        assert page.evaluate("typeof breachToneArt.schedule==='function'")
        response = page.reload()
        assert response and response.ok and response.from_service_worker, "offline reload not served by worker"
        page.wait_for_function("typeof breachToneArt!=='undefined' && typeof tone==='function'")
        assert not errors, errors
        print("Canonical document offline navigation and reload served by active worker.")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--reference", type=Path, required=True)
    p.add_argument("--out", type=Path, required=True)
    a = p.parse_args()
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path="/usr/bin/chromium")
        old, new = collect(browser, a.reference), collect(browser, ROOT)
        assert len(old) == len(new) == 44, (len(old), len(new))
        for x,y in zip(old,new,strict=True):
            assert x == y, y["name"]
        a.out.parent.mkdir(parents=True, exist_ok=True)
        a.out.write_text(json.dumps(new, indent=2)+"\n", encoding="utf-8")
        print(f"{len(new)} identical instrumented tone schedules and voice lifecycles", flush=True)
        offline(browser)
        browser.close()
    print("Fresh offline load passed. Audible quality not tested.")

if __name__ == "__main__":
    main()
