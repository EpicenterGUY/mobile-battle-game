"""Actual canvas size at the harvest finish. Same mixed cast as browser_b313_return."""
import argparse
from pathlib import Path
from browser_b313_return import lens, inject

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--out',required=True,type=Path)
    args=ap.parse_args()
    args.out.mkdir(exist_ok=True,parents=True)
    inject("frame.names=actors", """frame.image=cv.toDataURL().split(',')[1];frame.names=actors""")
    # Use the viewer's own camera. Start settled on the player before the hit.
    inject("camX=cx-vw*.5/scale;camY=cy-vh*.6/scale;", """
     camX=clamp(view.x-vw*.5/scale,0,Math.max(0,W-vw/scale));camY=verticalCamera(view.y);""")
    for w in (360,656):
        data=lens.run(lens.ROOT,w,True,None,[(18,'QMC',[103,107,111],89)])
        rows=[]
        for (_,_,side),a in data.items():
            frames=a['frames']
            assert all(not f['overlaps'] and len(f['tags'])==3 for f in frames)
            for j in (0,3):
                rows.append((str(side),[(f['label'],lens.load(f['image'])) for f in frames[j:j+3]]))
        lens.sheet(args.out/f'canvas-{w}.jpg',f'{w} / Q + Tempest / 120 Hz',rows,1)
        print(w,flush=True)

if __name__=='__main__':
    main()
