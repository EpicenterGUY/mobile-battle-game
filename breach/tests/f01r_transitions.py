"""Side-by-side, same-tick drawActor crops for the special cases in browser_f01r."""
import base64
import io
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from browser_f01r import FIXTURE, FREEZE_LOOP, VIEWPORT, OBSERVE, PREPARE, RUN, select_hero, serve, sync_playwright

# Use the same actor draw call, centered on a small canvas for inspection.
CROP = """() => {
 const paint=drawActor, tile=document.createElement('canvas');
 tile.width=160;tile.height=144;
 drawActor=function(actor,...args){
  if(!window.framesForReview||actor!==me)return paint.call(this,actor,...args);
  const saved=ctx;
  try{
   ctx=tile.getContext('2d');ctx.save();
   ctx.fillStyle='#203146';ctx.fillRect(0,0,160,144);
   ctx.translate(80,108);ctx.scale(1.45,1.45);ctx.translate(-actor.x,-actor.y);
   paint.call(this,actor,...args);
   ctx.restore();
   framesForReview.push(tile.toDataURL().split(',')[1]);
  }finally{ctx=saved}
 };
}"""


def collect(browser, root, scenes, ticks):
    with serve(root.resolve()) as url, browser.new_context(viewport=VIEWPORT) as context:
        page=context.new_page()
        page.add_init_script(f"({FREEZE_LOOP})();Math.random=()=>.37")
        page.goto(url)
        select_hero(page,39)
        page.evaluate(OBSERVE)
        page.evaluate('window.qaManualFrames=true')
        page.evaluate(CROP)
        for action,burst in scenes:
            page.evaluate(FIXTURE,dict(prepare=PREPARE,burst=burst))
            page.evaluate('window.framesForReview=[]; void 0')
            rows=page.evaluate(RUN, dict(action=action,dir=1,reduce=True))
            frames=page.evaluate('window.framesForReview')
            assert len(frames)==len(rows)
            for t in ticks:
                assert rows[t+1]['t']==t
                yield Image.open(io.BytesIO(base64.b64decode(frames[t+1]))).convert('RGB')


if __name__=='__main__':
    ref,src,dst=map(Path,sys.argv[1:])
    scenes=[('high',False),('down',True),('turn',False),('shift',False),
            ('r',False),('e',True),('q',False),('hit',False),('cancel',False)]
    ticks=[0,4,8,9,10,12]
    sheet=Image.new('RGB',(2240,1510),'#101926')
    d=ImageDraw.Draw(sheet)
    font=ImageFont.truetype('DejaVuSans-Bold.ttf',19)
    with sync_playwright() as pw, pw.chromium.launch(executable_path='/usr/bin/chromium') as br:
        for j,root in enumerate((ref,src)):
            x=130+j*1120
            color='#71f0d6' if j else '#edf3ff'
            d.text((x-110,7),('F-01-R' if j else 'F-01')+'   /   Reduced motion ON',fill=color,font=font)
            for i,t in enumerate(ticks):
                d.text((x+160*i,36),f't{t:02}',fill=color,font=font)
            for n,image in enumerate(collect(br,root,scenes,ticks)):
                row,col=divmod(n,len(ticks))
                action,burst=scenes[row]
                y=64+160*row
                sheet.paste(image,(x+160*col,y))
                if col==0:
                    d.text((x-116,y+56),action+'  '+('B' if burst else 'P'),fill=color,font=font)
    sheet.save(dst/'transitions.png')
