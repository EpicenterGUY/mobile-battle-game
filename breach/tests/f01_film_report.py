"""Combine untouched native crops and compare local joint displacements, no interpolation."""
import csv
import gzip
import json
import math
from pathlib import Path
import subprocess
import sys
from PIL import Image, ImageDraw


def measure(a,b):
    def arms(r):
        return sorted(r['arms'],key=lambda w:w[4])
    def points(r):
        return [r['tip'],r['center'],*[w[j:j+2] for w in arms(r) for j in (0,2)]]
    return [*[math.dist(x,y) for x,y in zip(points(a),points(b))],
            math.degrees(math.remainder(b['axis']-a['axis'],math.tau)),b['x']-a['x'],b['y']-a['y']]


def build(folder,out):
    options=[(1,1),(0,1),(1,0),(0,0)]
    versions=['ref','src']
    track={}
    table=[]
    for side in (1,-1):
        for move,red in options:
            for version in versions:
                name=f'{version}-film/{side}_{move}_{red}'
                block=track[name]=json.loads((folder/name/'track.json').read_text())
                frames=block['frames']
                assert len(frames)==176 and block['shoot']==[0,68,136] and block['scale']==1.55
                for shot in block['shoot']:
                    for t in range(shot+8,shot+11):
                        ds=measure(frames[t],frames[t+1])
                        table.append([version,side,move,red,shot,t,*[round(x,6) for x in ds]])
    with (out/'motion.csv').open('w') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow('version side move reduced shot t tip shoulder gripW gripE supportW supportE angleDeg dx dy'.split())
        writer.writerows(table)
    (out/'tracks.json.gz').write_bytes(gzip.compress(json.dumps(track,separators=(',',':')).encode(),mtime=0))
    raw=folder/'film.rgb'
    with raw.open('wb') as video:
        for side in (1,-1):
            for t in range(176):
                grid=Image.new('RGB',(448,760),'#121926')
                draw=ImageDraw.Draw(grid)
                for i,(move,red) in enumerate(options):
                    for j,version in enumerate(versions):
                        pos=224*j,190*i
                        with Image.open(folder/f'{version}-film/{side}_{move}_{red}'/str(t)) as im:
                            assert im.size==(224,166)
                            grid.paste(im,(pos[0],pos[1]+24))
                        label='{}  {}  {}  RM {}  t{:03d}'.format(['598dfe90','44350d10'][j],
                              'R' if side>0 else 'L','RUN' if move else 'IDLE','ON' if red else 'OFF',t)
                        draw.text((pos[0]+6,pos[1]+5),label,fill='#eef9ff' if not j else '#73eedd')
                video.write(grid.tobytes())
    for speed,fps in [('1x',120),('quarter',30)]:
        subprocess.run(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-s','448x760',
           '-pix_fmt','rgb24','-framerate',str(fps),'-i',str(raw),'-c:v','libx264','-threads','2',
           '-crf','21','-pix_fmt','yuv420p','-movflags','+faststart',str(folder/f'F01V-{speed}.mp4')],check=True)


if __name__=='__main__':
    build(Path(sys.argv[1]), Path(sys.argv[2]))
