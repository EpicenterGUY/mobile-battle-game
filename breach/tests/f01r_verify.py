"""Offline recheck of saved F-01-R combat, pose and film traces."""
from pathlib import Path
import json
import sys

from browser_f01r import CASES, JOINTS, compare
from f01_contract import read, verified
from f01_film_report import measure

src = Path(__file__).resolve().parents[1]/'evidence'
e = Path(sys.argv[1]) if len(sys.argv)>1 else src/'f01r'
v = src/'f01v'
before = read(e/'ref.json.gz')
after = read(e/'src.json.gz')
counts = verified(before, after)
assert len(after) == 1408 and after == read(v/'candidate.json.gz')
assert counts == read(v/'result.json')['counts']
assert (e/'self-test.txt').read_bytes() == (v/'self-test.txt').read_bytes()
assert read(e/'follow.json') == read(v/'follow.json')
assert read(e/'contact.json') == read(v/'contact.json')
full = read(e/'full.json')
assert full['passed'] and not full['dirty'] and len(full['steps']) == 27
assert full['head'] == '763bb28dceac757c801586e63ddbe39b4168854d'
damage = read(e/'b313-damage.json.gz')
assert damage['candidate'] == damage['reference'] and len(damage['reference']) == 206
assert all(v['ok'] for v in damage['candidate'].values())
print('F-01-V exact matches', len(after), counts, 'full 27, B312 206')

old, new = read(e/'poses.json.gz')
keys = {f'{setting}/{mode}/{side}/{action}'
        for setting in ('on','off') for mode in ('precision','burst')
        for side in (1,-1) for action in CASES + (('cancel',) if mode=='precision' else ())}
assert keys == old.keys() == new.keys() and len(keys) == 92
results = {k: compare(k,old[k],new[k]) for k in old}
assert read(e/'poses-summary.json') == dict(points=JOINTS,cases=results)
print('pose cases',len(results),'frames',sum(r['frames'] for r in results.values()),
      'shots',sum(r['shots'] for r in results.values()))
for k in ('residual','release','grip','axis'):
    print(k, max(r[k] for r in results.values()))

archive, tracks = read(v/'tracks.json.gz'), read(e/'tracks.json.gz')
assert archive.keys() == tracks.keys() and len(tracks) == 16
for side in (1,-1):
    for move in (1,0):
        for reduced in (1,0):
            key = f'{side}_{move}_{reduced}'
            left, right = [tracks[p+'-film/'+key] for p in ('ref','src')]
            assert left == archive['src-film/'+key]
            assert left['shoot'] == right['shoot'] == [0,68,136]
            assert left['scale'] == right['scale'] == 1.55
            assert len(left['frames']) == len(right['frames']) == 176
            for i,(a,b) in enumerate(zip(left['frames'],right['frames'])):
                assert a['t'] == b['t'] == i
                assert all(a[k]==b[k] for k in ('axis','center','x','y'))
                if not reduced or not 0<i%68<=9:
                    assert a == b
                if reduced and i%68 in (9,10):
                    assert b == archive['ref-film/'+key]['frames'][i]
            if not reduced:
                continue
            for shot in left['shoot']:
                def steps(block):
                    r=block['frames']
                    return [measure(r[t],r[t+1])[:6] for t in range(shot,shot+10)]
                l,r=steps(left),steps(right)
                maxima=[max(col) for col in zip(*r)]
                for i in (0,2,3,4,5):
                    assert maxima[i] < l[-1][i], (key,shot,i)
                print(key, shot, 'tip %.4f -> %.4f' % (l[-1][0],r[-1][0]),
                      'peak', *[round(v,4) for v in maxima])
