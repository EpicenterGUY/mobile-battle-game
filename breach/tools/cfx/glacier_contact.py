"""Separate real Glacier bonus damage from control success and inspect draw angles."""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tests'))
from browser_b313_glacier import lens

PROBE = """prepare=>{
 const setup=eval(prepare),cases={},angles=[];
 for(const name of ['fresh','chilled','lockout','absorbed','protected','stage2','echo']){
  elapsed=35;clearInput();setup({id:'glacier',side:1,dist:215,transcend:false});
  const [a,b]=actors;
  a.protect=0;b.hp=2000;b.protect=name==='protected'?1:0;b.slow=name==='fresh'?0:1;
  b.b66ccLock=name==='lockout'?elapsed+1:0;
  if(name==='absorbed'){
   b.hero=65;Object.assign(b132State(b),{shield:500,shieldUntil:elapsed+4});
  }
  fx=[];heroFields=[];walls=[];
  const stage=name==='echo'?4:name==='stage2'?2:3;
  b66h2Glacier(a,{x:b.x,y:b.y-28},0,stage===4);
  const field=heroFields.find(f=>f.b258Stage===stage);
  b66h2bImpact(field);
  const ult=fx.find(f=>f.style==='b258Ult');
  cases[name]={damage:2000-b.hp,slow:b.slow,shield:b.b132?.shield||0,
   disarm:b66s2Left(b,'disarm'),cuffs:ult.art.locks.length,
   shards:fx.filter(f=>f.b319Fracture).length};
 }
 const c=document.createElement('canvas').getContext('2d');
 const move=c.moveTo;
 for(const style of ['b258Launch','b258Hit'])for(const angle of [-2.45,-.68,0,.68,2.45,Math.PI]){
  let error;
  c.moveTo=function(...args){
   const m=c.getTransform();
   error??=Math.abs(Math.atan2(Math.sin(Math.atan2(m.b,m.a)-angle),Math.cos(Math.atan2(m.b,m.a)-angle)));
   return move.apply(this,args);
  };
  drawB285Effect(c,{style,team:0,x:0,y:0,r:18,angle,max:1,life:1},0,false);
  angles.push({style,angle,error});
 }
 return {cases,angles};
}"""


def measure(root):
    with lens.sync_playwright() as pw, pw.chromium.launch(executable_path='/usr/bin/chromium') as browser, lens.serve(root.resolve()) as url:
        page=browser.new_page(viewport={'width':1280,'height':800})
        page.add_init_script(lens.FREEZE_LOOP)
        page.goto(url)
        lens.select_hero(page,37)
        page.evaluate(lens.OBSERVE)
        page.evaluate('Math.random=()=>.37')
        return page.evaluate(PROBE,lens.PREPARE)


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--reference',type=Path,required=True)
    ap.add_argument('--out',type=Path,required=True)
    args=ap.parse_args()
    old,new=measure(args.reference),measure(lens.ROOT)
    args.out.write_text(json.dumps(dict(before=old,after=new),indent=1))
    for name,v in new['cases'].items():
        for key in ('damage','slow','shield','disarm','cuffs'):
            assert v[key]==old['cases'][name][key],(name,key)
        assert v['shards']==int(name in ('chilled','lockout')),name
        assert v['cuffs']==int(v['disarm']>0),name
    assert new['cases']['absorbed']['damage']==0 and new['cases']['absorbed']['shield']<500
    assert new['cases']['chilled']['damage']>new['cases']['fresh']['damage']
    assert max(row['error'] for row in new['angles'])<1e-5
