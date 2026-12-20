"""C-RETURN 02 film: the walk.py probe camera (160x100 world px at 3x, 20 px ground ticks), reference and
candidate side by side, for reversal D->A, reversal A->D and the 35% slow walk.

One image per 60 fps sample (two 120 Hz ticks). Render pinned like return02.py (adaptive quality level 0).
Writes PNG frames under OUT/<clip>/ and, with ffmpeg present, OUT/<clip>-1x.mp4 (60 fps) and -quarter.mp4.
Usage: return02_film.py REF CAND OUT [--heroes reaper,caliber,tecton]
"""
import argparse, base64, io, shutil, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, str(Path(__file__).resolve().parent))
from return02 import PROBE_PINNED  # noqa: E402
from walk import serve, FREEZE_LOOP, select_hero, OBSERVE, PREPARE, sync_playwright  # noqa: E402

CLIPS = {'reverse-DA': dict(inverse=False, slowEnd=60, frames=range(226, 286)),
         'reverse-AD': dict(inverse=True, slowEnd=60, frames=range(226, 286)),
         'slow35': dict(inverse=False, slowEnd=240, frames=range(40, 160))}


def grab(root, heroes):
    out = {}
    with sync_playwright() as pw, pw.chromium.launch(executable_path=shutil.which('chromium') or '/usr/bin/chromium') as b, serve(root) as url:
        pg = b.new_page(viewport={'width': 1280, 'height': 800})
        pg.add_init_script(f"({FREEZE_LOOP})();Math.random=()=>.37")
        pg.goto(url)
        select_hero(pg, 37)
        pg.evaluate(OBSERVE)
        pg.evaluate('window.qaManualFrames=true')
        for hero in heroes:
            for clip, c in CLIPS.items():
                fr = pg.evaluate(PROBE_PINNED, dict(prepare=PREPARE, id=hero, film=list(c['frames']), limit=max(c['frames'])+1,
                                                     inverse=c['inverse'], slowEnd=c['slowEnd']))['frames']
                out[hero, clip] = {r['f']: Image.open(io.BytesIO(base64.b64decode(r['image']))).convert('RGB')
                                   for r in fr if 'image' in r}
        pg.close()
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('ref', type=Path)
    ap.add_argument('cand', type=Path)
    ap.add_argument('out', type=Path)
    ap.add_argument('--heroes', default='reaper,caliber,tecton')
    ap.add_argument('--labels', default='C-RETURN 01 game,C-RETURN 02')
    a = ap.parse_args()
    heroes = a.heroes.split(',')
    left, right = a.labels.split(',')
    ref, cand = grab(a.ref.resolve(), heroes), grab(a.cand.resolve(), heroes)
    try:
        font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 15)
    except OSError:
        font = ImageFont.load_default()
    for clip, c in CLIPS.items():
        d = a.out/clip
        d.mkdir(parents=True, exist_ok=True)
        for n, f in enumerate(c['frames']):
            im = Image.new('RGB', (960, 300*len(heroes)+28), 'black')
            dr = ImageDraw.Draw(im)
            for k, hero in enumerate(heroes):
                for j, src in enumerate((ref, cand)):
                    im.paste(src[hero, clip][f], (480*j, 28+300*k))
                dr.text((6, 28+300*k+4), hero, fill='#ffe08a', font=font)
            dr.text((6, 6), left, fill='#cccccc', font=font)
            dr.text((486, 6), right, fill='#9ce9ff', font=font)
            dr.text((300, 6), f'{clip}  f{f}', fill='#ffe08a', font=font)
            dr.line((480, 28, 480, im.height), fill='#555', width=2)
            im.save(d/f'{n:04}.png')
        if shutil.which('ffmpeg'):
            for tag, fps, crf in (('1x', 60, 27), ('quarter', 15, 29)):
                subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(fps), '-i', str(d/'%04d.png'), '-c:v', 'libx264',
                                '-preset', 'slow', '-crf', str(crf), '-pix_fmt', 'yuv420p', '-movflags', '+faststart',
                                str(a.out/f'{clip}-{tag}.mp4')], check=True)
        print(clip, len(c['frames']), 'frames', flush=True)


if __name__ == '__main__':
    main()
