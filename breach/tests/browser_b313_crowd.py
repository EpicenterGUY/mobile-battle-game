"""B313 pass two. Matched Q frames in the real engine with three extra overlapping combatants."""
import argparse
import json
from pathlib import Path

import browser_b309_lens_compare as lens

CASES = [
    (7, 'Q', (1, 5, 11, 18, 26, 38, 54, 102, 108, 118), 150),
    (44, 'Q', (2, 9, 17, 26, 35, 48, 62, 71, 76, 86, 96), 150),
    (9, 'Q', (1, 4, 8, 12, 16, 19, 22, 26, 30, 40), 150),
]
EXTRA = """for(const [h,dx,team] of [[2,44,0],[54,97,1],[61,184,1]]){
 const extra=make(h,team,a.x+side*dx);place(extra,a.x+side*dx);
 extra.dummy=true;extra.protect=0;extra.hp=maxHP(extra)*.7;actors.push(extra);
}"""
ANCHOR = 'for(const x of actors)x.locomotion=makeLocomotion(x);'
assert lens.PROBE.count(ANCHOR) == 1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--reference', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    args.out.mkdir(exist_ok=True, parents=True)
    original = lens.PROBE
    for width in (360, 1280, 656):
        for crowd in (True, False):
            lens.PROBE = original.replace(ANCHOR, EXTRA + ANCHOR) if crowd else original
            tag = str(width) + ('-crowd' if crowd else '-solo')
            ref, new = [lens.run(root, width, width != 1280, None, CASES)
                        for root in (args.reference, lens.ROOT)]
            rows, results = [], {}
            for hero, cast, ticks, _ in CASES:
                for side in (1, -1):
                    a, b = ref[hero, cast, side], new[hero, cast, side]
                    assert a['ok'] and b['ok']
                    for i, view in enumerate(('ally', 'enemy')):
                        name = f"{a['slug']} {side:+} {view}"
                        results[name] = [v['enemy_' + view] for v in (a, b)]
                        assert results[name][0] == results[name][1], name
                        for label, data in [('first', a), ('second', b)]:
                            frames = data['frames'][i*len(ticks):(i+1)*len(ticks)]
                            assert len(frames) == len(ticks)
                            rows.append((name + ' ' + label,
                                         [(f['label'], lens.load(f['image'])) for f in frames]))
            lens.sheet(args.out / (tag + '.jpg'), tag + ' / Q / first vs second / 120 Hz', rows, .65)
            (args.out / (tag + '.json')).write_text(json.dumps(results, indent=1) + '\n')
            print(tag, 'OK', flush=True)


if __name__ == '__main__':
    main()
