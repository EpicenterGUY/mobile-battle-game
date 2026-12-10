"""B309 P3 Baryon ring-language options: concept overlays for the owner's choice.

Row 1 is the current game (real engine frame of the real cast). Rows 2-4 are concept sketches:
the real scene with no FX (idle pose, same camera), and the option drawn on top with the game's
own stroke helpers at true world scale (basic/S 105 px front, E field 115 px, Q 200 px). They are
proposals, not runtime code: nothing in index.html changes, and the sketches do not animate.

  python breach/tests/browser_b309_baryon_sketch.py --width 360 --out /tmp/b309
"""
import argparse
from base64 import b64decode
from io import BytesIO
from pathlib import Path

from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright

from browser_b293 import FREEZE_LOOP
from browser_quality import serve
from browser_regression import OBSERVE, PREPARE, ROOT, select_hero

PROBE = """({prepare,side,low,view})=>{
 const setup=eval(prepare),id=65,out=[];
 const place=(a,x,y=750)=>Object.assign(a,{x,px:x,y,py:y,ground:y===750,vx:0,vy:0,knock:0});
 const aimAt=(a,p)=>{mouse.active=true;mouse.x=(p.x-camX)*scale;mouse.y=(p.y-camY)*scale;};
 const reset=()=>{elapsed=35;clearInput();setup({id:'baryon',side,dist:300,transcend:false});platforms=[{x:0,y:750,w:W}];walls=[];reduceMotion=low;visualDensity=low?2:0;
  const [a,b,c]=actors;a.level=5;a.ultLock=0;a.arrivalAt=-100;a.mutations=[0,0];a.cool=[0,0,0,0,0];a.ult=100;
  place(a,W*.45);place(b,a.x+side*300);b.dummy=true;b.protect=0;b.hp=2000;place(c,a.x-side*90);c.dummy=true;c.protect=0;c.hp=maxHP(c)*.5;
  for(const x of actors)x.locomotion=makeLocomotion(x);return [a,b,c];};
 const tile=document.createElement('canvas'),tc=tile.getContext('2d');
 const shot=(a,b,label,sketch)=>{const cx=a.x+side*120,cy=a.y-50,saved=me,run=running;me=view==='ally'?a:b;running=false;
  try{camX=cx-vw*.5/scale;camY=cy-vh*.6/scale;shake=0;render(1,STEP);
   if(sketch){const k=cv.width/vw*scale;ctx.save();try{ctx.setTransform(k,0,0,k,-camX*k,-camY*k);sketch(a,b);}finally{ctx.restore();}}}
  finally{me=saved;running=run;}
  const ww=520,wh=250,ow=364,oh=175,s=cv.width/vw*scale;tile.width=ow;tile.height=oh;tc.imageSmoothingEnabled=false;tc.fillStyle='#182638';tc.fillRect(0,0,ow,oh);
  tc.drawImage(cv,cv.width*.5-ww/2*s,cv.height*.6-wh/2*s,ww*s,wh*s,0,0,ow,oh);out.push({label,image:tile.toDataURL().split(',')[1]});};
 const real=(k,t)=>{const [a,b]=reset(),p={x:b.x,y:b.y-28};for(let i=0;i<6;i++){clearInput();aimAt(a,p);tick(STEP);}
  if(k>=0){a.qaCastPoint=p;a.angle=Math.atan2(p.y-(a.y-28),p.x-a.x);syncFacing(a);a.cool[k]=0;skill(a,k);}
  for(let i=0;i<=t;i++){clearInput();aimAt(a,p);if(k<0)firing=i<60;tick(STEP);firing=false;if(i>=1)a.qaCastPoint=null;}
  a.qaCastPoint=null;return [a,b];};
 const idle=()=>{const [a,b]=reset(),p={x:b.x,y:b.y-28};for(let i=0;i<6;i++){clearInput();aimAt(a,p);tick(STEP);}fx=[];heroFields=[];shots=[];return [a,b];};
 // Colours: hero art in Baryon's identity colours; area boundary keeps the shared team semantics.
 const H=HERO[id].color,L=IDENTITIES[id][2],ally=view==='ally',team=ally?'#b9f4ff':'#ffb0a0',w=low?1.25:1;
 const bound=(x,y,r,lo,hi)=>{ctx.save();if(!ally)ctx.setLineDash([7,5]);arcLine(x,y,r,lo,hi,team,1.6*w);ctx.restore();};
 const dir=side,fa=side>0?0:Math.PI;
 const S={
  lens:{name:'1 gravity lens: pull lines bend into the gauntlet / lift columns on a floor ellipse / spiral horizon',
   B:(a)=>{const x=a.x+dir*18,y=a.y-30;bound(a.x,a.y-28,105,fa-1.16,fa+1.16);for(let i=-2;i<=2;i++){const ox=a.x+dir*100,oy=y+i*20;ctx.strokeStyle=i?L:H;ctx.lineWidth=b66FxWidth((i?2:3)*w);ctx.beginPath();ctx.moveTo(ox,oy);ctx.quadraticCurveTo(a.x+dir*55,y+i*6,x,y);ctx.stroke();}poly([[x,y-6],[x+dir*7,y],[x,y+6],[x-dir*3,y]],L,H,1.4);},
   E:(a)=>{ctx.save();ctx.strokeStyle=team;ctx.lineWidth=b66FxWidth(1.6*w);if(!ally)ctx.setLineDash([7,5]);ctx.beginPath();ctx.ellipse(a.x,a.y+2,115,16,0,0,TAU);ctx.stroke();ctx.restore();
    for(const dx of [-80,-40,0,40,80]){const h=dx?46:70;line(a.x+dx,a.y-2,a.x+dx,a.y-2-h,dx?L:H,(dx?1.6:2.6)*w);poly([[a.x+dx-6,a.y-h+6],[a.x+dx,a.y-h-4],[a.x+dx+6,a.y-h+6]],H,L,1.2);}},
   Q:(a)=>{const x=a.x,y=a.y-28;bound(x,y,200,0,TAU);for(let j=0;j<3;j++){ctx.strokeStyle=j?L:H;ctx.lineWidth=b66FxWidth(2.4*w);ctx.beginPath();for(let s=0;s<=24;s++){const t=s/24,ang=j*TAU/3+t*2.6,r=190*(1-t)+24*t;const px=x+Math.cos(ang)*r,py=y+Math.sin(ang)*r*.82;s?ctx.lineTo(px,py):ctx.moveTo(px,py);}ctx.stroke();}
    ctx.fillStyle='#05070bcc';ctx.beginPath();ctx.arc(x,y,20,0,TAU);ctx.fill();arcLine(x,y,22,0,TAU,L,2.2*w);}},
  debris:{name:'2 orbital debris: chips sucked toward the fist / orbiting shield plates / debris spiralling into the core',
   B:(a)=>{bound(a.x,a.y-28,105,fa-1.16,fa+1.16);for(let i=0;i<7;i++){const t=(i-3)/3,r=40+((i*37)%60),ang=fa+t*.9,px=a.x+Math.cos(ang)*r,py=a.y-28+Math.sin(ang)*r;
     line(px,py,px-Math.cos(ang)*14,py-Math.sin(ang)*14,L,1.4*w);ctx.save();ctx.translate(px,py);ctx.rotate(i);poly([[-4,-3],[4,-4],[3,4],[-3,3]],'#24344a',H,1.3);ctx.restore();}},
   E:(a)=>{bound(a.x,a.y-28,115,0,TAU);for(let i=0;i<6;i++){const ang=i*TAU/6+.3,px=a.x+Math.cos(ang)*40,py=a.y-28+Math.sin(ang)*40;ctx.save();ctx.translate(px,py);ctx.rotate(ang);poly([[-5,-11],[5,-8],[5,8],[-5,11]],'#6589b655',L,1.6);ctx.restore();}
    for(const dx of [-60,60])for(let k=0;k<3;k++)line(a.x+dx,a.y-10-k*16,a.x+dx,a.y-18-k*16,H,1.6*w);},
   Q:(a)=>{const x=a.x,y=a.y-28;bound(x,y,200,0,TAU);for(let i=0;i<16;i++){const ang=i*2.39,r=40+(i*53)%150,px=x+Math.cos(ang)*r,py=y+Math.sin(ang)*r*.82,tx=-Math.cos(ang-.5),ty=-Math.sin(ang-.5)*.82;
     line(px,py,px-tx*16,py-ty*16,L,1.3*w);ctx.save();ctx.translate(px,py);ctx.rotate(i);poly([[-4,-3],[4,-4],[3,4],[-3,3]],'#24344a',H,1.2);ctx.restore();}ctx.fillStyle='#05070bcc';ctx.beginPath();ctx.arc(x,y,14,0,TAU);ctx.fill();}},
  wedge:{name:'3 gauntlet pressure: forward chevrons / one hex shell with lift arrows / inward chevron wall and folding core',
   B:(a)=>{bound(a.x,a.y-28,105,fa-1.16,fa+1.16);for(let i=0;i<3;i++){const x=a.x+dir*(34+i*24),y=a.y-30,s=14+i*7;ctx.strokeStyle=i===1?H:L;ctx.lineWidth=b66FxWidth((3-i*.5)*w);ctx.beginPath();ctx.moveTo(x-dir*s*.6,y-s);ctx.lineTo(x,y);ctx.lineTo(x-dir*s*.6,y+s);ctx.stroke();}},
   E:(a)=>{const x=a.x,y=a.y-30,r=34;poly([...Array(6)].map((_,i)=>[x+Math.cos(i*TAU/6+Math.PI/6)*r,y+Math.sin(i*TAU/6+Math.PI/6)*r*1.15]),'#6589b633',L,2*w);
    ctx.save();ctx.strokeStyle=team;ctx.lineWidth=b66FxWidth(1.6*w);if(!ally)ctx.setLineDash([7,5]);ctx.beginPath();ctx.ellipse(a.x,a.y+2,115,14,0,0,TAU);ctx.stroke();ctx.restore();
    for(const dx of [-95,95])poly([[a.x+dx-7,a.y-20],[a.x+dx,a.y-34],[a.x+dx+7,a.y-20]],H,L,1.4);},
   Q:(a)=>{const x=a.x,y=a.y-28;bound(x,y,200,0,TAU);for(let i=0;i<10;i++){const ang=i*TAU/10,px=x+Math.cos(ang)*165,py=y+Math.sin(ang)*165,ux=Math.cos(ang),uy=Math.sin(ang);
     ctx.strokeStyle=H;ctx.lineWidth=b66FxWidth(2.4*w);ctx.beginPath();ctx.moveTo(px+uy*10+ux*10,py-ux*10+uy*10);ctx.lineTo(px,py);ctx.lineTo(px-uy*10+ux*10,py+ux*10+uy*10);ctx.stroke();}
    poly([[x,y-20],[x+16,y],[x,y+20],[x-16,y]],'#05070bcc',L,2*w);}},
 };
 const casts=[['B',-1,18],['S',0,18],['E',1,18],['Q',2,30]];
 for(const [c,k,t] of casts){const [a,b]=real(k,t);shot(a,b,'current '+c+' t'+t,null);}
 for(const key of ['lens','debris','wedge'])for(const [c] of casts){const [a,b]=idle();const f=S[key][c==='S'?'B':c];shot(a,b,key+' '+c,(A,B)=>f(A,B));}
 return {names:Object.fromEntries(Object.entries(S).map(([k,v])=>[k,v.name])),tiles:out};}"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--width', type=int, default=360, choices=(1280, 360, 656))
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    size = {1280: 800, 360: 840, 656: 728}[args.width]
    mobile = args.width != 1280
    with sync_playwright() as pw, pw.chromium.launch(executable_path='/usr/bin/chromium') as browser:
        with serve(ROOT) as url, browser.new_context(viewport={'width': args.width, 'height': size},
                                                   is_mobile=mobile, has_touch=mobile) as context:
            page = context.new_page()
            errors = []
            page.on('pageerror', lambda e: errors.append(str(e)))
            page.add_init_script(FREEZE_LOOP)
            page.goto(url)
            select_hero(page, 0)
            page.evaluate(OBSERVE)
            page.evaluate('window.qaManualFrames=true; Math.random=()=>.37')
            for view in ('ally', 'enemy'):
                for side in (1, -1):
                    r = page.evaluate(PROBE, dict(prepare=PREPARE, side=side, low=mobile, view=view))
                    tiles = [(t['label'], Image.open(BytesIO(b64decode(t['image']))).convert('RGB')) for t in r['tiles']]
                    tw, th = tiles[0][1].size
                    rows = [tiles[i:i + 4] for i in range(0, len(tiles), 4)]
                    names = ['current game (real cast frames)'] + [r['names'][k] for k in ('lens', 'debris', 'wedge')]
                    img = Image.new('RGB', (4 * (tw + 4) + 4, 22 + len(rows) * (th + 32)), '#10161f')
                    d = ImageDraw.Draw(img)
                    d.text((4, 4), f'66 baryon ring options @{args.width} side {side:+d} {view} view - rows 2-4: concept overlay on the idle scene, not runtime', fill='#ffd27a')
                    y = 22
                    for name, row in zip(names, rows):
                        d.text((4, y), name, fill='#9fe3ff')
                        for i, (label, t) in enumerate(row):
                            d.text((4 + i * (tw + 4) + 2, y + 14), label, fill='white')
                            img.paste(t, (4 + i * (tw + 4), y + 28))
                        y += th + 32
                    img.save(args.out / f'baryon-options-{args.width}{side:+d}-{view}.jpg', quality=78)
            assert not errors, errors


if __name__ == '__main__':
    main()
