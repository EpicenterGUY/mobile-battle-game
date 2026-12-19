"""Compare browser_b313_glacier outputs, retaining every raw delta.
For changed reduced rows, recapture old OFF gameplay at the same density.
"""
import json
import sys
from pathlib import Path

from browser_b313_glacier import BASE, MORE, lens


def combat(row):
    # 21 combat columns in browser_b313_blades, then variable-length FX.
    if not row['ok'] or not row.get('join', True) or not row['states']:
        raise ValueError('no Glacier activation')
    return [[s[:21] for s in row['track']], row['states'], row.get('sites'), row.get('chain')]


def main(ref, previous, current, output):
    result = {}
    for width in (360, 656, 1280):
        repeat = []
        for cast, ticks in (BASE | (MORE if width == 360 else {})).items():
            for side in (1, -1):
                key = f'{width}-{cast}-{side}'
                a, b = [json.loads((path/(key+'.json')).read_text()) for path in (previous, current)]
                if not a['track'] or len(a['states']) != len(b['states']):
                    raise ValueError(key)
                fields = ('track','states','scenes','sites','ok','join','chain')
                changes = [f for f in fields if a.get(f)!=b.get(f)]
                same = combat(a) == combat(b)
                result[key] = dict(rawChanges=changes, unchanged=same, canonical=same)
                if not same:
                    if width == 1280 or cast not in ('B','BC','BA','S','S1','S2','SK','EB'):
                        raise ValueError('unexpected combat delta '+key)
                    if side == 1:
                        repeat.append((37,cast,ticks,215))
                    elif not any(c[1]==cast for c in repeat):
                        repeat.append((37,cast,ticks,215))
        if repeat:
            original = lens.PROBE
            assert original.count('reduceMotion=low;') == 1
            lens.PROBE = original.replace('reduceMotion=low;', 'reduceMotion=false;')
            try:
                rows = lens.run(ref, width, True, None, repeat)
            finally:
                lens.PROBE = original
            for (_, cast, side), row in rows.items():
                key = f'{width}-{cast}-{side}'
                b = json.loads((current/(key+'.json')).read_text())
                result[key]['canonical'] = combat(row)==combat(b)
    output.write_text(json.dumps(result, indent=1))
    errors = [key for key,row in result.items() if not row['canonical']]
    print('conditions', len(result), 'raw unchanged', sum(not r['rawChanges'] for r in result.values()), 'canonical mismatches', errors)
    if len(result)!=72 or errors:
        raise SystemExit(1)


if __name__=='__main__':
    main(*map(Path,sys.argv[1:]))
