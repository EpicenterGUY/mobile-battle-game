"""Sample the actual drawActor rig on the first shot tick (unblocked only)."""
import json
import sys
from pathlib import Path
from browser_f01 import PROBE, OBSERVE, PREPARE, FREEZE_LOOP, sync_playwright, serve, select_hero

CHECK = """
  if(launch.length){
   const s=a.b122cVisualShot, begin=b170BeginArms;
   let tip;
   b170BeginArms=function(actor,r){
    if(actor===a)tip=r.b75e?.focus??r.point(r.def.tip);
    return begin(...arguments)
   };
   try{
    b437rUpdate(a,STEP);ctx.save();ctx.translate(190-a.x,220-a.y);drawActor(a,1);
   }finally{ctx.restore();b170BeginArms=begin}
   if(!tip||!s||s.blocked)throw Error('missing or blocked release');
   return {tip:[tip.x,tip.y],launch:[s.x-a.x,s.y-a.y],error:Math.hypot(tip.x+a.x-s.x,tip.y+a.y-s.y)};
  }
"""
sample = PROBE.replace('if(k>=0)ok=!!skill(a,k);',"""
 if(id==='monolith')return [b291SkillReason(a,k),!!skill(a,k)];
 if(k>=0)ok=!!skill(a,k);""").replace('if(b.hp!==hp)',CHECK+'if(b.hp!==hp)')
with sync_playwright() as pw, pw.chromium.launch(executable_path='/usr/bin/chromium') as br, serve(Path(sys.argv[1]).resolve()) as url:
    pg=br.new_page()
    pg.add_init_script(f"({FREEZE_LOOP})(); Math.random=()=>.37")
    pg.goto(url)
    select_hero(pg,37)
    pg.evaluate(OBSERVE)
    pg.evaluate('window.qaManualFrames=true')
    out={}
    for red in [False,True]:
        for hero in ['glacier','astraea','switchback','monolith']:
            for cast in (['E'] if hero=='monolith' else ['B','S'] if hero=='glacier' else ['B']):
                for mode in (['run'] if hero=='monolith' else ['idle','run','air']):
                    for side in [-1,1]:
                        row=pg.evaluate(sample,dict(prepare=PREPARE,id=hero,cast=cast,side=side,dist=162 if hero=='monolith' else 215,mode=mode,red=red))
                        if hero=='monolith':
                            assert row==['정지 설치',False],row
                        else:
                            out[f'{hero}/{cast}/{mode}/{side}/{int(red)}']=row['error']
    assert len(out)==48
    print('48 releases, 4 stationary-only rejections confirmed',max(out.values()))
    Path(sys.argv[2]).write_text(json.dumps(out,indent=1))
