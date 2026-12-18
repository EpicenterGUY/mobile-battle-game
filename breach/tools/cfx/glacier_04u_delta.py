"""04U delta: compare two browser_b313_glacier.py output folders (no --reference).

Everything must match except the visual life of the b258Ult cue: the same cues must
spawn at the same tick with the same style/x/y/angle/r; only their life and how many
later ticks they stay listed may differ. Hits, HP, slow, disarm, shots, positions,
cooldowns, fields (sites), join, chain, label counts/overlaps are compared exactly.
Usage: glacier_04u_delta.py BASE NEW OUT.json
"""
import json, sys
from pathlib import Path


def strip(row):
    return [v for v in row if not (isinstance(v, list) and v and v[0] == 'b258Ult')]


def ults(track):
    born = {}
    for t, row in enumerate(track):
        for v in row:
            if isinstance(v, list) and v and v[0] == 'b258Ult':
                key = tuple(v[1:5])
                if key not in born:
                    born[key] = [t, v[5], 0]
                born[key][2] += 1
    return born


def main():
    base, new, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
    report, cases = {}, 0
    for f in sorted(base.glob('*-*-*.json')):
        if f.name.startswith('report'):
            continue
        a, b = json.loads(f.read_text()), json.loads((new/f.name).read_text())
        cases += 1
        for key in ('states', 'sites', 'ok', 'join', 'chain'):
            assert a.get(key) == b.get(key), (f.name, key)
        assert [strip(r) for r in a['track']] == [strip(r) for r in b['track']], (f.name, 'track')
        sa = [[i, d, [s for s in st if s != 'b258Ult']] for i, d, st in a.get('scenes', [])]
        sb = [[i, d, [s for s in st if s != 'b258Ult']] for i, d, st in b.get('scenes', [])]
        assert sa == sb, (f.name, 'scenes')
        assert [x['count'] for x in a['frames']] == [x['count'] for x in b['frames']], f.name
        assert not any(x['overlaps'] for x in b['frames']), f.name
        assert [x['warnings'] for x in a['frames']] == [x['warnings'] for x in b['frames']], (f.name, 'warnings')
        ua, ub = ults(a['track']), ults(b['track'])
        assert sorted(ua) == sorted(ub), (f.name, 'cue spawn')
        assert all(ua[k][0] == ub[k][0] for k in ua), (f.name, 'cue tick')
        if ua:
            report[f.name[:-5]] = {str(ua[k][0]): [ua[k][2], ub[k][2]] for k in sorted(ua, key=lambda k: ua[k][0])}
    out.write_text(json.dumps(dict(cases=cases, ultTicksListed=report), indent=1)+'\n')
    print(cases, 'cases match outside b258Ult life;', len(report), 'with Q cues')


if __name__ == '__main__':
    main()
