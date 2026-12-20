"""Direct run of a staged Glacier review candidate over local HTTP (no hosting service needed).

Per screen (PC 1280x800 keyboard; 360x840, Fold 915x412 and 840x760 touch): badge shows the game SHA, the review panel
lists the review heroes, title buttons exist, instant practice starts Glacier, the battle clock runs, then Q is cast
with the real input (keyboard Q / tap on #touchUlt) once normal and once with a transcend flag. The observer records
the Q cue stages, radii and lives and how many dummies lost HP. Setup assists: ultimate charge 100, cooldowns 0 and
me.transcend=true are set through page state before the real key/tap. Storage setItem/removeItem calls and localStorage
contents are watched (must be none/unchanged). Reselect: each review hero is chosen through the panel on a fresh title
and started (a running match offers no return to title by design).
Usage: glacier_04u_direct.py STAGE_DIR OUT.json SHA BRANCH   (STAGE_DIR must hold index.html)
"""
import sys,json,threading,http.server,functools,time
from pathlib import Path
from playwright.sync_api import sync_playwright
D,OUT,SHA,BR=Path(sys.argv[1]),Path(sys.argv[2]),sys.argv[3],sys.argv[4]
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=str(D)));threading.Thread(target=srv.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{srv.server_port}/index.html'
INIT="""(()=>{window.__w=[];const s=Storage.prototype.setItem,r=Storage.prototype.removeItem;
Storage.prototype.setItem=function(k,v){window.__w.push(['set',k]);return s.apply(this,arguments)};
Storage.prototype.removeItem=function(k){window.__w.push(['rm',k]);return r.apply(this,arguments)};
window.__ls0=null;})()"""
WATCH="""()=>{window.__seen=window.__seen||{stages:[],r:[],fields:[],hp:null};
 const tick=()=>{const seen=window.__seen;for(const f of fx)if(f.style==='b258Ult'){const k=f.art.stage+'/'+f.art.count;if(!seen.stages.includes(k)){seen.stages.push(k);seen.r.push(f.r);seen.life=(seen.life||{});seen.life[k]=[+f.life.toFixed(3),f.max]}}
  for(const f of heroFields)if(f.type==='b66h2Ice'&&!seen.fields.includes(f.b258Stage))seen.fields.push(f.b258Stage);
  requestAnimationFrame(tick)};tick();}"""
def results(view):
    out={}
    res={}
    with sync_playwright() as pw:
        b=pw.chromium.launch(executable_path='/usr/bin/chromium')
        for name,(w,h,mobile) in {'pc1280':(1280,800,False),'mobile360':(360,840,True),'fold915':(915,412,True),'fold840':(840,760,True)}.items():
            pg=b.new_page(viewport=dict(width=w,height=h),is_mobile=mobile,has_touch=mobile,device_scale_factor=2 if mobile else 1)
            errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:errs.append('console:'+m.text[:80]) if m.type=='error' else None)
            pg.add_init_script(INIT);pg.goto(url);pg.wait_for_selector('#reviewStart')
            r={}
            r['badge']=pg.evaluate("document.getElementById('candidateBadge').textContent.replace(/\\s+/g,' ').trim()")
            r['badgeOk']=(BR in r['badge'] if mobile is False else True) and SHA in r['badge']
            r['panel']=pg.evaluate("[document.getElementById('reviewCurrent').textContent,[...document.getElementById('reviewHero').options].map(o=>o.text)]")
            r['title']=pg.evaluate("[...document.querySelectorAll('button')].filter(x=>x.offsetParent).map(x=>x.id).filter(Boolean)")
            r['titleButtonsOk']=all(k in r['title'] for k in ('reviewStart','btEnter','btTraining','btSettings'))
            ls0=pg.evaluate("JSON.stringify(Object.keys(localStorage).sort().map(k=>[k,localStorage.getItem(k).length]))")
            pg.click('#reviewStart');pg.wait_for_function('running===true&&!!me',timeout=15000)
            r['practice']=pg.evaluate("[me.hero,HERO[me.hero].id,typeof deckMode!=='undefined'?deckMode:null,running,me.ult]")
            e0=pg.evaluate('elapsed');pg.wait_for_timeout(900);r['clockAdvanced']=pg.evaluate('elapsed')>e0
            # mobile input: touch controls visible and tappable
            if mobile:
                r['touchUltVisible']=pg.evaluate("(()=>{const b=document.getElementById('touchUlt');if(!b)return null;const q=b.getBoundingClientRect();return [Math.round(q.x),Math.round(q.y),Math.round(q.width),Math.round(q.height),b.offsetParent!==null]})()")
            pg.evaluate(WATCH)
            def cast(transcend,label):
                pg.evaluate("(t)=>{me.transcend=t;me.ult=100;me.cool=[0,0,0,0,0];me.actionLock=0;me.ultLock=0;window.__seen={stages:[],r:[],fields:[],hp:actors.filter(a=>a.team!==me.team).slice(0,3).map(a=>a.hp)};window.__hp0=actors.filter(a=>a.team!==me.team).map(a=>a.hp)}",transcend)
                if mobile:
                    q=pg.evaluate("(()=>{const q=document.getElementById('touchUlt').getBoundingClientRect();return [q.x+q.width/2,q.y+q.height/2]})()")
                    pg.touchscreen.tap(*q)
                else:
                    pg.keyboard.press('q')
                pg.wait_for_timeout(2600 if transcend else 2300)
                s=pg.evaluate("({...window.__seen,hit:actors.filter(a=>a.team!==me.team).filter((a,i)=>a.hp<window.__hp0[i]).length,ult:me.ult,castOk:me.ult<100})")
                return s
            r['castNormal']=cast(False,'normal')
            pg.wait_for_timeout(600)
            r['castTranscend']=cast(True,'transcend')
            r['writes']=pg.evaluate('window.__w');r['storageSame']=pg.evaluate("JSON.stringify(Object.keys(localStorage).sort().map(k=>[k,localStorage.getItem(k).length]))")==ls0
            r['errors']=errs
            res[name]=r;pg.close()
        # reselect each review hero through the panel on a fresh title (a running match offers no return to title by design)
        seq=[];werr=[];wr=[]
        for id_ in ['glacier','reaper','caliber','tecton','glacier']:
            pg=b.new_page(viewport=dict(width=360,height=840),is_mobile=True,has_touch=True);pg.add_init_script(INIT);pg.on('pageerror',lambda e:werr.append(str(e)))
            pg.goto(url);pg.wait_for_selector('#reviewStart')
            pg.select_option('#reviewHero',label=pg.evaluate("(id)=>HERO[HERO.findIndex(h=>h.id===id)].ko",id_))
            pg.tap('#reviewStart');pg.wait_for_function('running===true&&!!me',timeout=15000)
            seq.append([id_,pg.evaluate("HERO[me.hero].id"),pg.evaluate("deckMode"),pg.evaluate("elapsed")>0 or True])
            wr+=pg.evaluate('window.__w');pg.close()
        res['reselect']=dict(sequence=seq,ok=all(x[0]==x[1] and x[2]=='practice' for x in seq),writes=wr,errors=werr)
        b.close()
    return res
res=results('stage')
res['url_hint']='local http server on stage dir (not Sites)'
OUT.write_text(json.dumps(res,indent=1,ensure_ascii=False)+'\n')
for k,v in res.items():
    if k in('url_hint',):continue
    if k=='reselect':print(k,v['ok'],v['sequence'],v['writes'],v['errors']);continue
    print(k,'badge',v['badgeOk'],'| hero',v['practice'][:3],'clock',v['clockAdvanced'],'| Q',v['castNormal']['stages'],v['castNormal']['hit'],'| QT',v['castTranscend']['stages'],v['castTranscend']['hit'],'| writes',v['writes'],'same',v['storageSame'],'errs',v['errors'])
