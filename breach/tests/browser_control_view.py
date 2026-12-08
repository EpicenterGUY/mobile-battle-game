"""Compare real engine control presentation and fresh offline module availability."""
import argparse
import json
from pathlib import Path
from playwright.sync_api import sync_playwright
from browser_quality import serve
from browser_regression import ROOT
from browser_b293 import FREEZE_LOOP

PROBE = """() => {
 const rows=[];
 const sample=label=>{const s={label,sound:$('sound').textContent,pressed:$('sound').getAttribute('aria-pressed'),panel:$('settingsPanel').hidden,menu:$('menu').hidden,notice:$('settingNotice').textContent,opener:$('settingsOpen').textContent,tab:settingTab,capture:captureKey};rows.push(s);return s;};
 const check=(v,label)=>{if(!v)throw Error(label);};
 const esc=()=>window.dispatchEvent(new KeyboardEvent('keydown',{code:'Escape',key:'Escape',bubbles:true,cancelable:true}));
 soundEnabled=false;syncSound();let s=sample('sound off');check(s.pressed==='false'&&s.sound==='효과음 OFF','off');
 soundEnabled=true;syncSound();s=sample('sound on');check(s.pressed==='true'&&s.sound==='효과음 ON','on');
 $('settingsOpen').click();s=sample('open settings');check(!s.panel&&s.menu&&s.notice===''&&s.tab==='touch','open');
 $('settingsKeys').click();const bind=$('settingBody').querySelector('[data-bind]');check(!!bind,'key bind');bind.click();s=sample('capture');check(!!s.capture,'capture');
 esc();s=sample('escape cancels capture');check(!s.panel&&s.capture===null,'escape capture');
 esc();s=sample('escape closes');check(s.panel&&!s.menu&&s.opener==='⚙ 조작 설정','close saved');
 $('settingsOpen').click();const set=Storage.prototype.setItem;
 try{Storage.prototype.setItem=function(){throw new DOMException('test quota','QuotaExceededError');};$('settingsClose').click();s=sample('close denied');check(s.panel&&!s.menu&&s.opener==='⚙ 조작 설정 (저장 불가)','denied');}finally{Storage.prototype.setItem=set;}
 $('settingsOpen').click();$('settingsClose').click();s=sample('saved again');check(s.opener==='⚙ 조작 설정','recovery');
 return rows;
}"""

def collect(browser, root):
    rows=[]
    with serve(root) as url:
        for name,width,height,touch in [('desktop',1280,720,False),('fold-cover',360,800,True),('fold-inner',800,650,True)]:
            with browser.new_context(viewport={'width':width,'height':height},has_touch=touch,service_workers='block') as context:
                page=context.new_page()
                errors=[]
                page.on('pageerror',lambda e:errors.append(str(e)))
                page.add_init_script(FREEZE_LOOP)
                page.add_init_script('window.qaManualFrames=true')
                page.goto(url+'index.html')
                page.wait_for_function("typeof syncSound==='function' && typeof $('settingsOpen').onclick==='function'")
                result=page.evaluate(PROBE)
                assert len(result)==8,(name,result)
                assert not errors,(name,errors)
                rows.append(dict(name=name,checkpoints=result))
    return rows

def offline(browser):
    with serve(ROOT) as url,browser.new_context() as context:
        page=context.new_page()
        errors=[]
        page.on('pageerror',lambda e:errors.append(str(e)))
        doc=url+'index.html'
        page.goto(doc)
        page.wait_for_function("""async () => {
          const r=await navigator.serviceWorker.ready;
          if(!r.active||!navigator.serviceWorker.controller)return false;
          for(const k of await caches.keys()){
            const c=await caches.open(k);
            if(await c.match(new URL('index.html',location.href)) &&
               await c.match(new URL('ui/control-view.js',location.href)))return true;
          }
          return false;
        }""")
        context.set_offline(True)
        response=page.reload()
        assert response and response.ok and response.from_service_worker
        assert page.evaluate("typeof breachShowSettings==='function'")
        assert len(page.evaluate(PROBE))==8
        assert not errors,errors

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--reference',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True)
    a=p.parse_args()
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path='/usr/bin/chromium')
        old,new=collect(browser,a.reference),collect(browser,ROOT)
        assert old==new,'control DOM presentation changed'
        offline(browser)
        browser.close()
    a.out.write_text(json.dumps(new,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print('24 control DOM checkpoints identical; fresh offline module passed. No installed migration or hardware claim.')

if __name__=='__main__':
    main()
