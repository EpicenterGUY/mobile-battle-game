"""Caliber review. Capture high aim and chamber states from the live B313 scene."""
import argparse, base64, io, json, math, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tests'))
from browser_b313_caliber import lens
import browser_b313_caliber_visibility as visibility


def aim_probe():
    js = lens.PROBE
    for old, new in [
        # B313 stills freeze the presentation clock. Advance it on every
        # rendered tick here so that the gun can actually return to carry.
        ("if(!ticks.includes(t))continue;", ""),
        ("me=view;running=false;", "const pause=paused;me=view;running=true;paused=false;"),
        ("running=run;me=keep;", "running=run;me=keep;paused=pause;"),
        ("out.poses.push", "if(!ticks.includes(t))continue;out.poses.push"),
        ("cast==='BU'||cast==='BD',up=cast==='BU'", "cast.endsWith('U'),up=steep"),
        ("steep?534:691", "steep?695:691"),
        ("const v=r.point(r.def.tip);", """const v=r.point(r.def.tip),root=r.point(1,1);
         const yaw=r.b437r?.yaw??r.flip;
         const gap=Math.hypot(root.x-r.body.lean-yaw*1.5,root.y-r.body.sh-2);"""),
        ("r.front.x,r.front.y]", "r.front.x,r.front.y,gap]"),
        (js[js.index('const frame={t,count:'):js.index('\n  }\n }finally{hit=damage;')],
         "out.frames.push({t,image:grab(a.x,a.y-44,132,124,2)});")
    ]:
        assert js.count(old) == 1
        js = js.replace(old, new)
    return js


def meter_probe():
    js = visibility.PROBE
    # Retain the actual SHIFT hit and recast. Isolate countdown and charge
    # samples at a fixed location without advancing enemy AI.
    js = js[:js.index('  for(let i=0;i<45')] + """
  const start=elapsed;
  for(const [dt,n] of [[0,0],[2,1],[4,2],[6.7,3],[7.1,3]]){
   elapsed=start+dt;a.tenthCharge=n;a.tenthUntil=elapsed+7;
   frame('time '+dt);syncResourceHUD(a);
   const chip=[...$('statusChips').children].find(x=>x.textContent.includes('압력'));
   if(!chip)throw Error($('statusChips').textContent);
   row.hud=chip.textContent;
   const r=chip.getBoundingClientRect(),p=chip.parentNode.getBoundingClientRect();
   row.fits=r.left>=p.left-1&&r.right<=p.right+1&&r.bottom<=p.bottom+1&&r.width>0;
  }
 """ + js[js.index(' }finally{drawWardrobeHead='):]
    return js


def unpack(v):
    return Image.open(io.BytesIO(base64.b64decode(v))).convert('RGB')


def capture(browser, root, out, tag):
    ticks = [0, 3, 6, 10, 16, 24, 36, 56, 84]
    board = Image.new('RGB', (264*len(ticks), 280*4), '#111f2a')
    font = ImageFont.truetype('DejaVuSans-Bold.ttf', 16)
    results = {}
    with lens.serve(root) as url:
        page = browser.new_page(viewport=dict(width=1280,height=800),device_scale_factor=2)
        errors = []
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.add_init_script(lens.FREEZE_LOOP)
        page.goto(url)
        lens.select_hero(page, 34)
        page.evaluate(lens.OBSERVE)
        page.evaluate('window.qaManualFrames=true;Math.random=()=>.37')
        for i, (cast,side) in enumerate([('BU',1), ('BU',-1), ('QU',1), ('QU',-1)]):
            data = page.evaluate(aim_probe(), dict(prepare=lens.PREPARE,cast=cast,side=side,
                                                   ticks=ticks,dist=85,low=False))
            assert data['ok'] and not errors, errors
            p = data['poses'][0][1]
            assert math.dist(p[:2], data['launch'][:2]) < .001 and math.sin(p[2]) < -.85
            for j, (t, pose) in enumerate(data['poses']):
                assert pose and math.dist(pose[3:5],pose[5:7]) > 5, (i,t,pose)
                x, y = j*264, i*280
                board.paste(unpack(data['frames'][j]['image']), (x,y+30))
                ImageDraw.Draw(board).text((x+6,y+3),f"{cast[0]}   {'L' if side<0 else 'R'}   /   t +{t:02}",font=font,fill='#93e7dc')
            results[cast+str(side)] = {k:data[k] for k in ['poses','launch','hits']}
        page.close()
    board.save(out/f'aim-{tag}.jpg',quality=94,subsampling=0)
    board = Image.new('RGB', (880,3*164), '#111f2a')
    for i, size in enumerate([(360,800),(915,412),(840,760)]):
        scene = visibility.scene
        old = scene.PROBE
        try:
            scene.PROBE = meter_probe()
            rows = scene.run(browser,root,size,True)[-5:]
        finally:
            scene.PROBE = old
        for j,row in enumerate(rows):
            assert row['n']==min(j,3) and row['locked']==(j!=4)
            board.paste(unpack(row.pop('png')), (176*j,164*i+30))
            ImageDraw.Draw(board).text((176*j+5,164*i+4),f"{size[0]}   /   {row['label']}",font=font,fill='#ffdb93')
        results[str(size[0])] = rows
    board.save(out/f'meter-{tag}.png')
    return results


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--out', type=Path, required=True)
    ap.add_argument('--reference', type=Path, required=True)
    args=ap.parse_args()
    args.out.mkdir(exist_ok=True,parents=True)
    with lens.sync_playwright() as pw, pw.chromium.launch(executable_path='/usr/bin/chromium') as browser:
        results={}
        for tag,root in [('old',args.reference.resolve()),('new',Path(__file__).resolve().parents[3])]:
            results[tag]=capture(browser,root,args.out,tag)
    (args.out/'aim-meter.json').write_text(json.dumps(results,ensure_ascii=False,indent=1))
    for k in ('BU1','BU-1','QU1','QU-1'):
        old, new = [results[tag][k] for tag in ('old','new')]
        assert old['launch']==new['launch'] and old['hits']==new['hits']
        assert math.dist(old['poses'][-1][1],new['poses'][-1][1]) < .001, k
    for w in ('360','915','840'):
        for row in results['new'][w]:
            assert row['fits'] and ('밀폐' if row['locked'] else '개방') in row['hud'], row

if __name__=='__main__':
    main()
