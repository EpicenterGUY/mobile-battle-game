"""Capture fixed-tick controls and actual 04S tag owners. Arguments: checkout, output, views."""
import sys,json,base64
from pathlib import Path
import glacier_d03 as d
from glacier_d03 import lens
root,out=Path(sys.argv[1]).resolve(),Path(sys.argv[2])
out.mkdir(exist_ok=True)
with lens.sync_playwright() as pw,pw.chromium.launch(executable_path='/usr/bin/chromium') as browser,lens.serve(root) as url:
 for view in sys.argv[3:]:
  if view=="--":break
  w,h,dpr={'mobile':(360,840,3),'pc':(1280,800,1),'cover':(915,412,2.625),'inner':(840,760,2),'low':(360,840,1)}[view]
  pg=browser.new_page(viewport={'width':w,'height':h},device_scale_factor=dpr,is_mobile=w<1000,has_touch=w<1000)
  errors=[]
  pg.on('pageerror',lambda e:errors.append(str(e)))
  pg.add_init_script(f"({lens.FREEZE_LOOP})();Math.random=()=>.37")
  pg.goto(url)
  lens.select_hero(pg,37)
  pg.evaluate(lens.OBSERVE)
  pg.evaluate('window.qaManualFrames=true')
  for c in ('idle','X','EM','QM','QM-enemy'):
   if len(sys.argv)>3 and '--' in sys.argv and c not in sys.argv[sys.argv.index('--')+1:]:continue
   cast=c.split('-')[0]
   ticks=d.CASES.get(cast,d.CASES['X'])
   if view=='mobile' and cast!='idle':
    ticks=sorted(set(ticks+list(range(0,{'X':54,'EM':52,'QM':232}[cast],2))))
   js=d.probe().replace('(vw===1280?tile:cv)','cv').replace('frame.scale=scale;',"""frame.scale=scale;frame.crop=[(cx-camX)*scale*cv.width/vw,(cy-camY)*scale*cv.height/vh,scale*cv.width/vw];""")
   js=js.replace('frame.scale=scale;',"""frame.tags=window.qaTags;frame.scale=scale;""")
   pg.evaluate("""()=>{if(!window.qaTagHook&&typeof b321PaintTags==='function'){
     window.qaTagHook=true;
     const paint=b321PaintTags;
     b321PaintTags=function(){
       window.qaTags=b321Tags.map(t=>[actors.indexOf(t.a),t.x,t.y,t.lock]);
       return paint();
     };
    }}""")
   data=pg.evaluate(js,dict(prepare=lens.PREPARE,id=37,cast=cast,side=1,dist=78 if cast in ('X','idle') else 215,ticks=ticks,low=view=='low',attribute=c.endswith('enemy')))
   assert not errors and data['ok'],errors
   for f in data['frames']:
    raw=base64.b64decode(f.pop('image'))
    (out/f"{view}-{c}-{f['t']:03}.jpg").write_bytes(raw)
   (out/f'{view}-{c}.json').write_text(json.dumps({k:data.get(k) for k in ('frames','track','states','pulse','sites','join')},separators=(',',':')))
  print(view,flush=True)
  pg.close()
