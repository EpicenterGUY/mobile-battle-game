"""Capture Quiver's actual pre/post combat frames and Web Audio cue sequences."""
import argparse
import base64
import json
import wave
from pathlib import Path
from PIL import Image, ImageDraw
from io import BytesIO

from playwright.sync_api import sync_playwright

from browser_b293 import FREEZE_LOOP
from browser_b299 import VIEWPORTS, live_input
from browser_quality import serve
from browser_quiver_quality import POSE, save_png
from browser_regression import OBSERVE, PREPARE, ROOT, select_hero


FIGHT = """async ({prepare,low,side,form,action,capture,candidate})=>{
 const fixture=eval(prepare),originalTone=tone,originalRandom=Math.random;
 const stages=[],frames=[],sounds=[];
 const marks=new Set([0,5,10,15,21,28,36,42,50,57,72,88]);
 const expected={q:['quiverQLaunch','quiverOutboundHit','quiverTurn','quiverReturnPoint','quiverReturnHit'],
                 e:form?['quiverReserve','quiverVolley','quiverVolleyHit']:
                        ['quiverPrecisionLaunch','quiverPrecisionHit','quiverRecover']};
 elapsed=35;paused=true;clearInput();
 fixture({id:'quiver',side,dist:190,charge:3});
 const [a,b]=actors;
 for(const actor of actors)actor.x=actor.px=actor.x+1000;
 platforms=[{x:0,y:750,w:W}];
 a.level=10;a.ultLock=0;a.arrivalAt=-100;a.ammo=4;
 b132State(a).form=form;a.angle=side===1?0:Math.PI;syncFacing(a);
 a.locomotion=makeLocomotion(a);reduceMotion=low;
 const start=elapsed,hp=b.hp,seen=new Set();
 try{
  tone=(freq,end,dur,vol,type='triangle',delay=0)=>{
   sounds.push([elapsed-start+delay,freq,end,dur,vol,type]);
  };
  Math.random=()=>.37;
  if(!skill(a,action==='q'?2:1))throw Error('review cast rejected');
  for(let n=0;n<=88;n++){
   if(n){clearInput();tick(STEP);}
   for(const cue of fx)if(cue.kind==='b134'&&cue.hero===68&&!seen.has(cue)){
    seen.add(cue);stages.push([n,cue.type,cue.stage??null,cue.x,cue.y]);
   }
   if(!marks.has(n))continue;
   camX=a.x-vw/scale*(side===1?.28:.72);
   camY=a.y-vh/scale*.70;shake=0;
   if(side<0)me=b;
   try{render(1,0);}finally{me=a;}
   if(!capture)continue;
   const cn=document.createElement('canvas');
   cn.width=480;cn.height=Math.round(480*vh/vw);
   cn.getContext('2d').drawImage(cv,0,0,cn.width,cn.height);
   frames.push(cn.toDataURL());
  }
 }finally{tone=originalTone;Math.random=originalRandom;}
 if(candidate&&expected[action].some(type=>!stages.some(row=>row[1]===type)))
  throw Error('missing expected stage: '+JSON.stringify(stages.map(s=>s.slice(0,3))));
 if(b.hp>=hp||!sounds.length)throw Error('review lacked contact or audio');
 // Replay the actual game tone events through its Web Audio scheduler at their simulation times.
 const sampleRate=24000,output=new OfflineAudioContext(1,sampleRate,sampleRate);
 const liveContext=window.AudioContext,liveAudio=audio,liveGain=sfxGain;
 let bus;
 try{
  // Use the game’s mixer and limiter with an offline destination.
  window.AudioContext=function(){return output;};
  audio=null;sfxGain=null;
  audioUnlock();
  bus=sfxGain;
 }finally{
  window.AudioContext=liveContext;audio=liveAudio;sfxGain=liveGain;
 }
 if(!bus)throw Error('game audio mixer unavailable');
 for(const [at,freq,end,dur,vol,type] of sounds)
  breachToneArt.schedule(output,bus,freq,end,dur,vol,type,at,()=>{},()=>{});
 const values=(await output.startRendering()).getChannelData(0);
 const pcm=new Int16Array(values.length);
 for(let i=0;i<values.length;i++)pcm[i]=Math.round(Math.max(-1,Math.min(1,values[i]))*32767);
 const bytes=new Uint8Array(pcm.buffer);
 let raw='';for(let i=0;i<bytes.length;i+=8192)raw+=String.fromCharCode(...bytes.subarray(i,i+8192));
 return {frames,stages,sounds,sampleRate,pcm:btoa(raw),damage:hp-b.hp};
}"""


def capture(browser, root, output, candidate):
    result = {}
    with serve(root) as url:
        for width, height in VIEWPORTS:
            mobile = width != 1280
            with browser.new_context(viewport={'width': width, 'height': height},
                                     is_mobile=mobile, has_touch=mobile,
                                     service_workers='block') as context:
                page = context.new_page()
                errors = []
                page.on('pageerror', lambda error: errors.append(str(error)))
                page.add_init_script(FREEZE_LOOP)
                page.goto(url, wait_until='domcontentloaded')
                select_hero(page, 68)
                page.evaluate(OBSERVE)
                page.evaluate('window.qaManualFrames=true')
                for action, form in (('e', 0), ('e', 1), ('q', 0), ('q', 1)):
                    for side in ([1,-1] if not mobile else [1 if width == 360 else -1]):
                        key = f'{width}-{action}-{form}-{side}'
                        result[key] = page.evaluate(FIGHT, dict(prepare=PREPARE, side=side,
                            form=form, action=action, low=mobile or side<0, capture=True,
                            candidate=candidate))
                if not mobile:
                    poses = page.evaluate(POSE, dict(prepare=PREPARE, heroes=['quiver',
                        'switchback','caliber','vantage','fulcrum','reaper','orbit','aurora',
                        'vark','nox','glyph','rampart','tecton']))
                    for hero, samples in poses.items():
                        for row in samples:
                            if row['deg'] not in (0,45,135,180,270):
                                continue
                            name = f'{hero}-pose-{row["form"]}-{int(row["ground"])}-{row["deg"]}.png'
                            save_png(output/name, row['png'])
                assert not errors, errors
    return result


def save_audio(path, trial):
    with wave.open(str(path), 'wb') as audio:
        audio.setparams((1, 2, trial['sampleRate'], 0, 'NONE', 'not compressed'))
        audio.writeframes(base64.b64decode(trial.pop('pcm')))


def review_frames(before, after, label):
    # Preserve each viewport's native aspect ratio rather than shrinking portrait
    # captures into a landscape-only panel. Compare at identical per-pair scale.
    frames = []
    for tick, (old, new) in enumerate(zip(before, after, strict=True)):
        images = [Image.open(BytesIO(base64.b64decode(data.split(',', 1)[1]))).convert('RGB')
                  for data in (old, new)]
        assert images[0].size == images[1].size
        for image in images:
            image.thumbnail((480, 800))
        w, h = images[0].size
        panel = max(w, 220)
        frame = Image.new('RGB', (panel * 2, h + 30), '#0d1720')
        draw = ImageDraw.Draw(frame)
        for i, (image, version) in enumerate(zip(images, ('B302 main', 'Quiver candidate'))):
            x = i * panel
            frame.paste(image, (x + (panel-w)//2, 30))
            draw.text((x+5, 7), f'{version} / {tick+1}', fill='white')
        frames.append(frame)
    return frames


def compare(browser, before_root, out):
    before_dir, after_dir = out/'main', out/'candidate'
    before_dir.mkdir(parents=True, exist_ok=True)
    after_dir.mkdir(parents=True, exist_ok=True)
    before = capture(browser, before_root, before_dir, False)
    after = capture(browser, ROOT, after_dir, True)
    assert before.keys() == after.keys()
    for key, baseline in before.items():
        candidate = after[key]
        pictures = review_frames(baseline.pop('frames'), candidate.pop('frames'), key)
        pictures[0].save(out/(key+'.gif'), save_all=True, append_images=pictures[1:],
                         duration=105, loop=0)
        pictures[7].save(out/(key+'.png'))
        save_audio(before_dir/(key+'.wav'), baseline)
        save_audio(after_dir/(key+'.wav'), candidate)
    (out/'timeline.json').write_text(json.dumps({'before': before, 'after': after}, indent=2)+'\n')
    print(f'{len(after)} paired playfield sequences, with stance and Web Audio captures', flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--reference',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    parser.add_argument('--live-input',action='store_true')
    args = parser.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    with sync_playwright() as pw, pw.chromium.launch(executable_path='/usr/bin/chromium') as browser:
        compare(browser,args.reference,args.out)
        if args.live_input:
            live_input(browser,args.out,((68,'quiver'),))


if __name__ == '__main__':
    main()
