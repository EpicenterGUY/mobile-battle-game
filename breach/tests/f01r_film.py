"""Measure every release and combine same-tick game crops. No temporal resampling."""
from contextlib import ExitStack
import csv
import gzip
import json
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from f01_film_report import measure

folder = Path(sys.argv[1])
versions = ('ref', 'src')
archive = json.loads(gzip.decompress((Path(__file__).resolve().parents[1] /
    'evidence/f01v/tracks.json.gz').read_bytes()))
tracks = {}
fields = 'tip shoulder gripW gripE supportW supportE angleDeg dx dy'.split()
with (folder/'motion.csv').open('w') as f:
    writer = csv.writer(f, lineterminator='\n')
    writer.writerow('version side move reduced shot t'.split()+fields)
    for side in (1,-1):
        for move in (1,0):
            for reduced in (1,0):
                key = f'{side}_{move}_{reduced}'
                for v in versions:
                    name = f'{v}-film/{key}'
                    block = tracks[name] = json.loads((folder/name/'track.json').read_text())
                    assert block['shoot'] == [0,68,136] and block['scale'] == 1.55 and block['dpr'] == 1
                    frames = block['frames']
                    assert [r['t'] for r in frames] == list(range(176))
                    for shot in block['shoot']:
                        for t in range(shot, shot+12):
                            step = measure(frames[t], frames[t+1])
                            writer.writerow([v,side,move,reduced,shot,t,*[round(x,8) for x in step]])
                old = tracks['ref-film/'+key]
                assert old == archive['src-film/'+key]
                for a,b in zip(old['frames'], frames):
                    assert all(a[k] == b[k] for k in ('axis','center','x','y','t'))
                    if not reduced or not 0 < a['t']%68 <= 9:
                        assert a == b
                    if reduced and a['t']%68 in (9,10):
                        assert b == archive['ref-film/'+key]['frames'][a['t']]
(folder/'tracks.json.gz').write_bytes(gzip.compress(json.dumps(tracks,separators=(',',':')).encode(),mtime=0))

font = '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
large, medium, small = [ImageFont.truetype(font,n,index=1) for n in (28,21,17)]
ink, blue, grey, gold = '#edf3ff','#71f0d6','#b4c4d7','#ffd396'
def tile(v, side, move, red, t):
    with Image.open(folder/f'{v}-film/{side}_{move}_{red}'/str(t)) as im:
        assert im.size == (224,166)
        return im.convert('RGB')

def compose(side,t):
    canvas=Image.new('RGB',(960,1080),'#101926')
    d=ImageDraw.Draw(canvas)
    shot=t//68+1
    k=t%68
    label='우향' if side==1 else '좌향'
    d.text((24,10),'SWITCHBACK   /   발사 후 복귀',font=large,fill=ink)
    d.text((936,17),f'{label}     {shot}번째 발사  +{k:02d}틱      t{t:03d}',font=medium,fill=gold if k<=10 else grey,anchor='ra')
    for j,v in enumerate(versions):
        x=24+464*j
        color=blue if j else ink
        d.rectangle((x,64,x+447,66),fill=color)
        d.text((x,70),['기존   F-01    ·    44350d10','수정   F-01-R    ·    763bb28d'][j],font=medium,fill=color)
        for m,top in [(1,108),(0,482)]:
            d.text((x,top),('이동' if m else '정지')+'    /    동작 감소 ON    ·    2× 확대',font=small,fill=grey)
            canvas.paste(tile(v,side,m,1,t).resize((448,332),Image.Resampling.NEAREST),(x,top+32))
            d.text((x+224*(1-m),866),('이동' if m else '정지')+'   /   OFF   ·   원배율',font=small,fill=grey)
            canvas.paste(tile(v,side,m,0,t),(x+224*(1-m),898))
    return canvas

sheet=Image.new('RGB',(5*224,4*210),'#101926')
d=ImageDraw.Draw(sheet)
for i,t in enumerate([0,4,8,9,10]):
    for j,(move,v) in enumerate([(1,'ref'),(1,'src'),(0,'ref'),(0,'src')]):
        x,y=i*224,j*210
        label=('이동' if move else '정지')+('   기존' if v=='ref' else '   수정')
        d.text((x+9,y+8),f'{label}    ON     t{t:02d}',font=small,fill=ink if v=='ref' else blue)
        sheet.paste(tile(v,1,move,1,t),(x,y+40))
sheet.save(folder/'release.png')
with ExitStack() as stack:
    encoders = []
    for speed,fps in [('1x',120),('quarter',30)]:
        cmd=['ffmpeg','-v','error','-y','-f','rawvideo','-s','960x1080','-pix_fmt','rgb24',
             '-framerate',str(fps),'-i','-','-c:v','libx264','-preset','veryfast',
             '-threads','2','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',
             str(folder/f'F01R-{speed}.mp4')]
        encoders.append(stack.enter_context(subprocess.Popen(cmd,stdin=subprocess.PIPE)))
    for side in (1,-1):
        for t in range(176):
            frame=compose(side,t).tobytes()
            for proc in encoders:
                proc.stdin.write(frame)
    for proc in encoders:
        proc.stdin.close()
        code = proc.wait()
        assert code == 0
