"""Summarise drawSilhouetteLeg, b170BeginArms and final B169_WRISTS coordinates at 60 fps."""
from pathlib import Path
from statistics import median,mean
import sys,json,math
def med(a):return round(median(a),3) if a else None
def pct(a,p=.95):return round(sorted(a)[math.ceil(p*len(a))-1],3) if a else None
def span(a):return round(max(a)-min(a),3) if a else None
def pair(a):return zip(a,a[1:])
def contact(leg):return leg[2]>=-.25
def section(rows):
    land=[];slip=[];stance=[];knee=[];ankle=[];tip=[];elbow=[];hands=[];above=0;air=0;reach=[]
    for r in rows:
        assert len(r['legs'])==2
        if not any(contact(l) for l in r['legs']):air+=1
        for l in r['legs']:
            above+=l[4]<l[6]
            reach.append(math.dist(l[:2],l[5:7]))
    for u,v in pair(rows):
        for i,(a,b) in enumerate(zip(u['legs'],v['legs'])):
            if contact(b) and not contact(a):
                land.append((v['f'],i,v['x'],v['x']+b[0]))
            if contact(a) and contact(b):
                d=abs(u['x']+a[0]-v['x']-b[0]);slip.append(d)
                if a[7] and b[7]:stance.append(d)
            knee.append(math.dist(a[3:5],b[3:5]));ankle.append(math.dist(a[:2],b[:2]))
        tip.append(math.dist(u['top'][4:6],v['top'][4:6]))
        for a in u['arms']:
            for b in v['arms']:
                if a[4]==b[4]:
                    hands.append(math.dist(a[:2],b[:2]))
                    elbow.append(math.dist(a[2:4],b[2:4]))
    alt=[(a,b) for a,b in pair(land) if a[1]!=b[1]]
    n=sum(abs(b[2]-a[2]) for a,b in alt)
    dx=sum(abs(u['x']-v['x']) for u,v in pair(rows))
    duration=sum(b[0]-a[0] for a,b in alt)/60
    return dict(frames=len(rows),speed=round(mean(abs(r['v']) for r in rows),2),
      path=round(dx,3),contacts=len(land),alternations=len(alt),contactFrames=[a[0] for a in land],
      ms=round(1000*duration/len(alt),2) if alt else None,
      stepsPerSec=round(len(alt)/duration,3) if duration else None,
      travelPerStep=round(n/len(alt),2) if alt else None,
      footprintStep=med([abs(b[3]-a[3]) for a,b in alt]),ankleSweep=[span([r['legs'][i][0] for r in rows]) for i in range(2)],
      slip=med(slip),slip95=pct(slip),plant=med(stance),plant95=pct(stance),plantPairs=len(stance),
      unsupported=air,kneeAboveHip=above,maxReach=round(max(reach),3),
      knee95=pct(knee),ankle95=pct(ankle),shoulderY=span([r['top'][1] for r in rows]),
      leanX=span([r['top'][0] for r in rows]),tipY=span([r['top'][5] for r in rows]),
      tip95=pct(tip),elbow95=pct(elbow),hand95=pct(hands))
def analyze(game):
    a=game['frames']
    assert len(a)==750
    land=next(f for f in range(420,510) if not a[f-1]['ground'] and a[f]['ground'])
    reload=[r for r in a if r['reload']>0]
    full=abs(a[180]['v'])
    d={k:section(a[s:e]) for k,s,e in [('slow',20,60),('accel',60,85),('forward',90,240),
      ('reverse',240,270),('back',270,380),('stop',380,410),('land',land,510),('attack',510,562)]}
    if reload:d['reload']=section(reload)
    d['events']=dict(landing=land,airFrames=sum(not r['ground'] for r in a),reloadFrames=len(reload),
       weaponAmmo=game['ammo'],attackFrames=sum(r['attack']>0 for r in a),projectileFrames=sum(bool(r['shots']) for r in a),
       accel90ms=round(next(i+1 for i,f in enumerate(a[60:]) if f['v']>=.9*full)*1000/60,1),
       reverse90ms=round(next(i+1 for i,f in enumerate(a[240:]) if f['v']<=-.9*full)*1000/60,1),
       stopMs=round(next(i+1 for i,f in enumerate(a[380:]) if abs(f['v'])<1)*1000/60,1),
       minWallClearance=min(r['wall']-r['x'] for r in a if r['wall']))
    return d
if __name__=='__main__':
    root=Path(sys.argv[1]);out={}
    for hero in ('reaper','caliber','tecton'):
        d=json.loads((root/(hero+'-new.json')).read_text())
        assert d==json.loads((root/(hero+'-old.json')).read_text()),hero
        out[hero]=analyze(d)
    Path(sys.argv[2]).write_text(json.dumps(out,indent=1)+'\n')
