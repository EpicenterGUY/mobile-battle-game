"""Sample shared cast, team, damage and boundary rendering outside Tecton, plus hostile Tecton casts."""
import argparse
import base64
import hashlib
import json
import os
import shutil
from pathlib import Path

from tecton_check import ROOT, run, sync_playwright

PROBE = """prepare=>{
 const setup=eval(prepare),results={};
 for(const id of ['rupture','rampart','trigon','tecton'])for(const k of [0,1,2])for(const side of [-1,1]){
  elapsed=12;clearInput();paused=true;Math.random=()=>.37;
  setup({id,dist:70,side,charge:3});
  const [a,b]=actors;
  if(HERO[a.hero].id!==id)throw Error(id);
  platforms=[{x:0,y:750,w:W}];a.face=side;syncFacing(a);a.arrivalAt=-100;
  a.cool[k]=0; a.ult=100;
  camX=a.x-vw/scale*.5;camY=a.y-vh/scale*.62;shake=0;
  skill(a,k);
  for(let t=1;t<=7;t++)tick(STEP);
  if(id==='tecton')me=b;
  try{
   shake=0;render(1,STEP);
   const c=document.createElement('canvas');c.width=540;c.height=370;
   c.getContext('2d').drawImage(cv,370,281,540,370,0,0,540,370);
   results[id+'-'+k+'-'+side]=c.toDataURL().split(',')[1];
  }finally{me=a;}
 }
 return results;
}"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--reference', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    args.out.mkdir(exist_ok=True, parents=True)
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.getenv('CHROMIUM') or shutil.which('chromium'))
        old, new = (run(browser, root, PROBE) for root in (args.reference, ROOT))
        browser.close()
    hashes = {}
    for key in old:
        values = [base64.b64decode(data[key]) for data in (old, new)]
        hashes[key] = [hashlib.sha256(v).hexdigest() for v in values]
        if key.startswith('tecton-'):
            for v, tag in zip(values, ('before', 'after')):
                (args.out / f'{tag}-{key}.png').write_bytes(v)
    (args.out / 'isolation.json').write_text(json.dumps(hashes, indent=1) + '\n')
    assert len(hashes) == 24
    for key, (before, after) in hashes.items():
        assert (before != after) == key.startswith('tecton-'), key
    print('18 identical other-hero crops, 6 changed hostile Tecton crops')


if __name__ == '__main__':
    main()
