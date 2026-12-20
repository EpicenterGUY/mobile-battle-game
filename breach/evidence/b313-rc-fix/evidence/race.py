"""Reproduce D03's online event with the worker still offline. Run in a temporary browser."""
from pathlib import Path
import sys,json
from playwright.sync_api import sync_playwright
from browser_quality import serve
root=Path(sys.argv[1]).resolve()
N=int(sys.argv[2])
mode=sys.argv[3]
with serve(root) as url,sync_playwright() as pw,pw.chromium.launch(executable_path='/usr/bin/chromium') as br:
 with br.new_context(viewport={'width':840,'height':760},is_mobile=True,has_touch=True,device_scale_factor=2) as ctx:
  p=ctx.new_page()
  p.set_default_timeout(8500)
  events=[]
  p.on('requestfailed',lambda r:events.append(['page',r.failure]) if 'buildCheck' in r.url else None)
  p.on('response',lambda r:events.append(['page',r.status,r.from_service_worker]) if 'buildCheck' in r.url else None)
  ctx.on('requestfailed',lambda r:events.append(['worker',r.failure]) if 'buildCheck' in r.url and r.service_worker else None)
  p.goto(url,wait_until='networkidle')
  p.wait_for_function('navigator.serviceWorker.controller!==null')
  worker=ctx.service_workers[0]
  # Passive observer: record worker network fetches, preserving the Promise returned to the game.
  worker.evaluate("""()=>{self.log=[];const native=fetch;self.fetch=function(r,...a){
   const q=native.call(this,r,...a);
   if(r.url?.includes('buildCheck')){const e={online:navigator.onLine};log.push(e);q.then(v=>e.status=v.status,x=>e.error=x.message)}return q;
  }}""")
  for i in range(N):
   ctx.set_offline(True)
   response=p.reload(wait_until='networkidle')
   assert response.ok and response.from_service_worker
   assert not p.evaluate('navigator.onLine')
   events.clear()
   worker.evaluate('()=>{self.log=[]}')
   if mode=='split':
    # Hold the worker offline through the online event, then release it.
    c=br.new_browser_cdp_session()
    target=next(t['targetId'] for t in c.send('Target.getTargets')['targetInfos'] if t['type']=='service_worker' and t['url']==url+'sw.js')
    sid=c.send('Target.attachToTarget',{'targetId':target,'flatten':False})['sessionId']
    replies=[]
    c.on('Target.receivedMessageFromTarget',lambda x:replies.append(json.loads(x['message'])))
    def send(k,method,params):
     c.send('Target.sendMessageToTarget',{'sessionId':sid,'message':json.dumps(dict(id=k,method=method,params=params))})
     for _ in range(50):
      if any(x.get('id')==k for x in replies):break
      p.wait_for_timeout(10)
     assert not next(x for x in replies if x.get('id')==k).get('error'),replies[-1]
    send(1,'Network.enable',{})
    send(2,'Network.emulateNetworkConditions',dict(offline=True,latency=0,downloadThroughput=-1,uploadThroughput=-1))
   ctx.set_offline(False)
   p.wait_for_function("navigator.onLine && /최신 버전|버전 확인 실패/.test(btPwaStatus.textContent)")
   first=p.locator('#btPwaStatus').text_content()
   initial=events[:]
   obs=worker.evaluate('()=>self.log')
   if mode=='split':
    c.detach()
   if '실패' in first or mode=='split':
    with p.expect_response(lambda r:'buildCheck=' in r.url) as ret:
     p.locator('#btUpdate').click()
    assert ret.value.ok
    p.wait_for_function("btPwaStatus.textContent.includes('최신 버전')")
   print(json.dumps(dict(root=root.name,mode=mode,trial=i+1,first=first,events=initial,worker=obs,final=p.locator('#btPwaStatus').text_content()),ensure_ascii=False),flush=True)
