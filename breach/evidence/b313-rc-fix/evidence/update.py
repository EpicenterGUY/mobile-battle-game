"""Local, same-origin upgrade via title button. Hash served scripts and installed CacheStorage."""
import sys,json,hashlib,re,tempfile
from pathlib import Path
from urllib.parse import urlsplit
from playwright.sync_api import sync_playwright
from browser_quality import serve,StaticFiles
from browser_b296 import SAVE_PROFILE, READ_SAVE
from browser_d03 import VIEWS
old,new=map(lambda x:Path(x).resolve(),sys.argv[1:3])
mode=sys.argv[3]
def digest(data):return hashlib.sha256(data).hexdigest()
def sha(root,name):return digest((root/'breach'/(name or 'index.html')).read_bytes())
def savehash(s):return digest(json.dumps(s,sort_keys=True).encode())
def files(root):return re.search(r"const resources=\[(.*?)\];",(root/'breach/sw.js').read_text())[1].replace("'","").split(',')
def cache(v):return 'breach-offline-v'+str(v)+'-b'+str(v)
SNAP="""async key=>{
const c=await caches.open(key),out={};
for(const req of await c.keys()){
 const res=await c.match(req);
 const raw=await crypto.subtle.digest('SHA-256',await res.arrayBuffer());
 out[req.url.split('/breach/')[1]]=Array.from(new Uint8Array(raw),b=>b.toString(16).padStart(2,'0')).join('');
}
return out;
}"""
def run(browser,name):
 w,h,dpr=VIEWS[name]
 with tempfile.TemporaryDirectory() as tmp,browser.new_context(viewport=dict(width=w,height=h),is_mobile=name!='pc',has_touch=name!='pc',device_scale_factor=dpr) as ctx:
  t=Path(tmp)
  site=t/'breach'
  site.symlink_to(old/'breach',target_is_directory=True)
  with serve(t) as url:
   p=ctx.new_page()
   p.set_default_timeout(20000)
   js=re.findall(r'<script[^>]* src="\./([^"?]+)',(new/'breach/index.html').read_text())
   errors=[];active=[];checks=[]
   p.on('pageerror',lambda err:errors.append(str(err)))
   def loaded(r):
    if r.request.resource_type in ('document','script') and r.url.startswith(url):active.append(r)
   p.on('response',loaded)
   p.on('response',lambda r:print(r.url,r.status,r.from_service_worker,file=sys.stderr,flush=True) if 'buildCheck=' in r.url else None)
   p.on('requestfailed',lambda r:print(r.url,r.failure,file=sys.stderr,flush=True))
   p.on('pageerror',lambda e:print("PAGE",e,file=sys.stderr,flush=True))
   def ready(v):
    p.wait_for_function("v=>typeof BREACH_BUILD==='string'&&BREACH_BUILD===v&&!!navigator.serviceWorker.controller",arg='B'+str(v))
    p.wait_for_load_state('networkidle')
    for i in range(50):
     info=p.evaluate("""async()=>{const r=await navigator.serviceWorker.getRegistration();return [await caches.keys(),r?.active?.state,r?.waiting?.state,r?.installing?.state,navigator.serviceWorker.controller?.state]}""")
     if i in [0,15,49]:print('ready',info,file=sys.stderr,flush=True)
     if info[0]==[cache(v)] and info[1]=='activated':break
     p.wait_for_timeout(200)
    else:raise AssertionError(info)
   def verify(v,stage):
    root=old if v==312 else new
    ref={f:sha(root,f) for f in files(root)}
    actual=p.evaluate(SNAP,cache(v))
    mismatch=sorted(f for f in actual.keys()|ref.keys() if actual.get(f)!=ref.get(f))
    read={urlsplit(r.url).path.split('/breach/')[1] or 'index.html':digest(r.body()) for r in active}
    wrong=sorted(f for f in set(read)|set(js)|{'index.html'} if read.get(f)!=sha(root,f))
    record=dict(stage=stage,build=p.evaluate('BREACH_BUILD'),cache=cache(v),entries=len(actual),cacheDiff=mismatch,
     loaded=len(read),loadedDiff=wrong,local=p.evaluate('()=>({...localStorage})')==saved,
     restored=p.evaluate(READ_SAVE)==profile,expected=savehash(ref),actual=savehash(actual))
    checks.append(record)
    print(record,file=sys.stderr,flush=True)
    active.clear()
   p.goto(url)
   ready(312)
   p.evaluate(SAVE_PROFILE)
   p.evaluate("""()=>{localStorage.setItem('breach.net.endpoint','ws://127.0.0.1:8181');localStorage.setItem('rc-other','keep');}""")
   saved=p.evaluate('()=>({...localStorage})')
   active.clear()
   p.reload()
   ready(312)
   profile=p.evaluate(READ_SAVE)
   assert profile['selected']=='switchback' and profile['controls']==['u',77] and profile['lab']['transcend'] and profile['reduced'] and not profile['sound']
   verify(312,'old')
   (t/'next').symlink_to(new/'breach',target_is_directory=True)
   (t/'next').replace(site)
   p.evaluate("window.dispatchEvent(new Event('focus'))")
   p.wait_for_function("btBuild.textContent.includes('B313')")
   p.locator('#btUpdate').click()
   ready(313)
   verify(313,'first')
   p.reload()
   ready(313)
   verify(313,'reload')
   ctx.set_offline(True)
   assert p.reload().from_service_worker
   ready(313)
   verify(313,'offline')
   assert p.evaluate("""async()=>{try{return !(await fetch('./index.html?buildCheck=offline',{cache:'no-store'})).ok}catch{return true}}""")
   print('before',p.evaluate('()=>[navigator.onLine,btPwaStatus.textContent,location.href,navigator.serviceWorker.controller?.scriptURL]'),file=sys.stderr,flush=True)
   with p.expect_response(lambda r:'buildCheck=' in r.url and 'offline' not in r.url) as req:
    ctx.set_offline(False)
    p.wait_for_timeout(400)
    print('after',p.evaluate('()=>[navigator.onLine,btPwaStatus.textContent]'),file=sys.stderr,flush=True)
   print("online",req.value.url,req.value.status,req.value.from_service_worker,file=sys.stderr,flush=True)
   assert req.value.ok and not req.value.from_service_worker
   p.wait_for_function("btPwaStatus.textContent.includes('최신 버전')")
   ctx.set_offline(True)
   assert p.reload().from_service_worker
   ready(313)
   verify(313,'offline-again')
   print(json.dumps(dict(view=name,mode=mode,keys=sorted(saved),saveHash=savehash(saved),errors=errors,checks=checks)),flush=True)
   return not errors and all(not (a['loadedDiff'] or a['cacheDiff']) and a['local'] and a['restored'] for a in checks)
if mode=='warm':
 orig=StaticFiles.end_headers
 def headers(self):
  if self.path.split('?')[0].endswith('.js') and '/sw.js' not in self.path:self.send_header('Cache-Control','public, max-age=600')
  orig(self)
 StaticFiles.end_headers=headers
with sync_playwright() as pw,pw.chromium.launch(executable_path='/usr/bin/chromium') as br:
 results=[run(br,name) for name in (sys.argv[4:] or VIEWS)]
 sys.exit(0 if all(results) else 1)
