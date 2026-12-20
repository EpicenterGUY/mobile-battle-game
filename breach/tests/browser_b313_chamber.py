"""Read actual chamber closure and recoil frames in the B306 sealed-Q case."""
import argparse
from pathlib import Path
from PIL import Image
import browser_b306 as scenario
import browser_b309_lens_compare as lens


def capture(browser, root, current):
    old = scenario.PROBE
    # Keep the original skill calls, but sample the lock transition at 120 Hz.
    probe = old[:old.index(" for(const name of")] + " for(const name of ['sealed']){\n" + old[old.index('  paused=true;'):]
    probe = probe.replace("run(.12);images.push(frame());run(.25);", """
      for(let t=0;t<45;t++){
       if([0,4,8,12,16,20,30,44].includes(t))images.push(frame());
       clearInput();tick(STEP);
      }
    """)
    scenario.PROBE = probe
    try:
        return scenario.run(browser,root,(360,840),current)['sealed']['images']
    finally:
        scenario.PROBE = old


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--reference',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    args=parser.parse_args()
    rows=[]
    with lens.sync_playwright() as pw,pw.chromium.launch(executable_path='/usr/bin/chromium') as browser:
        for label,root,current in [('BEFORE',args.reference,False),('AFTER',lens.ROOT,True)]:
            frames=capture(browser,root,current)
            tiles=[]
            for title,url in zip(['start','lock 0','4','8','12','16','20','30','44','Q launch','Q hit','decay'],frames,strict=True):
                img=lens.load(url.split(',')[1])
                x,y=int(img.width*.43),int(img.height*.70)
                tile=img.crop((x-45,y-105,x+155,y+10)).resize((400,230),Image.Resampling.NEAREST)
                tiles.append((title,tile))
            for i in range(0,len(tiles),4):
                rows.append((label,tiles[i:i+4]))
    lens.sheet(args.out,'Caliber  /  S hit, cycle, Q  /  360',rows,1)


if __name__=='__main__':
    main()
