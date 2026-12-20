"""Compare isolated Glacier effects, without compositing the map or other units."""
import sys,json,shutil
from pathlib import Path
from playwright.sync_api import sync_playwright
js="""()=>{
 const cv=document.createElement('canvas');cv.width=cv.height=400;
 const ctx=cv.getContext('2d',{willReadFrequently:true});ctx.translate(200,200);
 const paint=(style,r,art,q,enemy,low,layer='both')=>{
  ctx.clearRect(-200,-200,400,400);
  // 04U: the Q pulse reads elapsed seconds. Probe it on its original 0.40 s
  // clock so phase q means the same moment before and after.
  const max=style==='Ult'?.4:1;
  drawB285Effect(ctx,{x:0,y:0,r,style:'b258'+style,life:(1-q)*max,max,angle:.37,team:+enemy,art},0,low,layer);
 };
 const results={shots:[],zones:[]};
 for(const low of [0,1])for(const enemy of [0,1]){
  for(const [name,r,shell] of [['Launch',16,false],['Hit',18,false],['Hit',85,true],['Hit',115,true]]){
   for(const q of [0,.18,.4,.75]){
    paint(name,r,{shell},q,enemy,low);
    results.shots.push(cv.toDataURL());
   }
  }
  for(const stage of [1,2,3,4]){
   const r=[0,160,115,75,75][stage];
   for(const name of ['Warning','Ult']){
    paint(name,r,{stage,count:4},.32,enemy,low,'behind');
    const p=ctx.getImageData(0,0,400,400).data;
    let inside=0,holes=0,spill=0;
    for(let x=-200;x<200;x++)for(let y=-200;y<200;y++){
     const d=Math.hypot(x+.5,y+.5),a=p[((y+200)*400+x+200)*4+3];
     if(d<r-2){inside++;if(!a)holes++;}
     if(d>r+3&&a)spill++;
    }
    results.zones.push({name,enemy,low,stage,r,inside,holes,spill,center:p[(200*400+200)*4+3]});
   }
  }
 }
 return results;
}"""
def probe(browser,root):
    pg=browser.new_page()
    pg.add_script_tag(path=str(root/'breach'/'b285-fx.js'))
    rows=pg.evaluate(js)
    pg.close()
    return rows
with sync_playwright() as pw,pw.chromium.launch(executable_path=shutil.which('chromium')) as browser:
    a,b=[probe(browser,Path(p)) for p in (sys.argv[1],'.')]
    shots=a.pop('shots')
    assert shots==b.pop('shots')
    print(len(shots),'identical',sum(bool(z['holes']) for z in b['zones']),max(z['spill'] for z in b['zones']))
    Path(sys.argv[2]).write_text(json.dumps(dict(identicalShots=len(shots),before=a,after=b),indent=1))
    assert not any(z['holes'] or not z['center'] for z in b['zones'])
