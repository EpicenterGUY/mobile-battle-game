"""04U-V delta: compare two browser_b313_glacier.py output folders (run without --reference).

Both folders must hold exactly the expected 72 case files (360: base+more casts, 656/1280: base
casts, two sides). Empty, missing, extra or malformed input is rejected.

Everything must match exactly except the approved visual life of the Glacier Q cue (b258Ult)
and the third-hit sliver (b319Fracture), and the display duration that follows from it:
 - states, sites, ok, join, chain, frame label counts/overlaps/warnings, scenes without b258Ult,
   and every track row with its b258Ult entries removed (HP, positions, cooldowns, slow, shots...).
 - spawns (object-identity log added to the probe in 04U-V): one record per created cue, kept in
   creation order, never merged by position or radius. View, creation tick, style, x, y, r, stage
   and count must be identical, in the same order.
 - created life: base max = BASE life, new max = the approved table (B322_ICE_LIFE / B322_ICE_CHIP
   read from --approved, default this checkout's b285-fx.js), and the in-tick offset
   max - first life equal on both sides.
 - display: removal tick - creation tick = ceil(first life * 120) on both sides; a cue still alive
   at the end of the track must outlive it. The per-tick b258Ult count in track must equal the
   live cues in spawns (log and track agree).
 - required Q pulses per view: Q-family t30/90/150 (r 160/115/75), QD t30 only, QT t30/90/150/204
   (r 160/115/75/75, stage 1-4 of 4); every other cast none.
Usage:
  glacier_04u_delta.py BASE NEW OUT.json [--approved b285-fx.js]
  glacier_04u_delta.py --self-test BASE NEW OUT.json   # synthetic failures must all be rejected
"""
import argparse, copy, json, math, re, shutil, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[2]/'tests'))
from browser_b313_glacier import BASE as CAST_BASE, MORE as CAST_MORE  # noqa: E402

STEP = 1/120
BASE_LIFE = {'b258Ult': .40, 'b319Fracture': .32}
CASE_RE = re.compile(r'^(360|656|1280)-([A-Z0-9]+)-(-?1)\.json$')


class Reject(Exception):
    pass


def need(cond, *msg):
    if not cond:
        raise Reject(' '.join(str(m) for m in msg))


def expected_cases():
    out = set()
    for w in (360, 656, 1280):
        for c in (CAST_BASE | CAST_MORE if w == 360 else CAST_BASE):
            for side in (-1, 1):
                out.add(f'{w}-{c}-{side}')
    return out


def approved(path):
    src = Path(path).read_text()
    m = re.search(r"const B322_ICE_LIFE=\{([^}]*)\},B322_ICE_CHIP=([0-9.]+)", src)
    need(m, 'no approved life table in', path)
    table = {k: float(v) for k, v in re.findall(r"'(\d/\d)':([0-9.]+)", m.group(1))}
    need(len(table) == 7, 'approved table incomplete', table)
    return table, float(m.group(2))


def load(folder):
    folder = Path(folder)
    need(folder.is_dir(), 'not a folder', folder)
    names = {p.name for p in folder.glob('*.json') if not p.name.startswith('report-')}
    need(names, 'empty input', folder)
    bad = sorted(n for n in names if not CASE_RE.match(n))
    need(not bad, 'unexpected files', folder, bad[:5])
    got, want = {n[:-5] for n in names}, expected_cases()
    need(got == want, 'case set differs', folder, 'missing', sorted(want-got)[:6], 'extra', sorted(got-want)[:6])
    need(len(got) == 72, 'expected 72 cases, got', len(got))
    data = {}
    for name in sorted(got):
        try:
            d = json.loads((folder/f'{name}.json').read_text())
        except Exception as e:  # malformed
            raise Reject(f'malformed {folder}/{name}.json: {e}')
        need(isinstance(d, dict), 'not an object', name)
        for key in ('track', 'states', 'frames', 'ok'):
            need(key in d, 'missing key', key, name)
        need(d['track'] and len(d['track']) % 2 == 0, 'empty or odd track', name)
        need(isinstance(d.get('spawns', []), list), 'bad spawns', name)
        data[name] = d
    return data


def strip(row):
    return [v for v in row if not (isinstance(v, list) and v and v[0] == 'b258Ult')]


def required(cast):
    if cast in ('Q', 'QC', 'QK', 'QR', 'QM'):
        return [(30, 160, 1, 3), (90, 115, 2, 3), (150, 75, 3, 3)]
    if cast == 'QD':
        return [(30, 160, 1, 3)]
    if cast == 'QT':
        return [(30, 160, 1, 4), (90, 115, 2, 4), (150, 75, 3, 4), (204, 75, 4, 4)]
    return []


def check_side(name, d, life_of, tag):
    """Spawn log is complete, consistent with the track and its durations follow the created life."""
    n = len(d['track'])//2
    spawns = d.get('spawns', [])
    for rec in spawns:
        need(isinstance(rec, list) and len(rec) == 11 and rec[0] in ('ally', 'enemy'), tag, 'bad spawn record', name, rec)
        view, t, style, x, y, r, life, mx, stage, count, end = rec
        need(style in BASE_LIFE, tag, 'unknown style', name, style)
        want = life_of(style, stage, count)
        need(abs(mx-want) < 1e-9, tag, 'created life', name, style, stage, count, mx, '!=', want)
        span = math.ceil(life/STEP-1e-6)
        if end is None:
            need(t+span > n-1, tag, 'cue vanished from the log early', name, rec)
        else:
            need(end-t == span, tag, 'display duration', name, rec, 'expected', span)
    for vi, view in enumerate(('ally', 'enemy')):
        rows = d['track'][vi*n:(vi+1)*n]
        for t, row in enumerate(rows):
            on_track = sum(1 for v in row if isinstance(v, list) and v and v[0] == 'b258Ult')
            live = sum(1 for s in spawns if s[0] == view and s[2] == 'b258Ult' and s[1] <= t and (s[10] is None or t < s[10]))
            need(on_track == live, tag, 'track and spawn log disagree', name, view, 't', t, on_track, live)
        cast = name.split('-')[1]
        got = [(s[1], s[5], s[8], s[9]) for s in spawns if s[0] == view and s[2] == 'b258Ult']
        need(got == required(cast), tag, 'Q pulses', name, view, got, 'expected', required(cast))


def compare(base, new, table, chip):
    base_life = lambda style, stage, count: BASE_LIFE[style]
    new_life = lambda style, stage, count: chip if style == 'b319Fracture' else table[f'{stage}/{count}']
    report = {}
    for name in sorted(base):
        a, b = base[name], new[name]
        for key in ('states', 'sites', 'ok', 'join', 'chain'):
            need(a.get(key) == b.get(key), 'differs', name, key)
        need(len(a['track']) == len(b['track']), 'track length', name)
        for t, (ra, rb) in enumerate(zip(a['track'], b['track'])):
            need(strip(ra) == strip(rb), 'track row', name, t)
        sa = [[i, dmg, [s for s in st if s != 'b258Ult']] for i, dmg, st in a.get('scenes', [])]
        sb = [[i, dmg, [s for s in st if s != 'b258Ult']] for i, dmg, st in b.get('scenes', [])]
        need(sa == sb, 'scenes', name)
        need([f['count'] for f in a['frames']] == [f['count'] for f in b['frames']], 'label count', name)
        need(not any(f['overlaps'] for f in b['frames']), 'label overlap', name)
        need([f.get('warnings') for f in a['frames']] == [f.get('warnings') for f in b['frames']], 'warnings', name)
        check_side(name, a, base_life, 'base')
        check_side(name, b, new_life, 'new')
        ka = [s[:6] + s[8:10] for s in a.get('spawns', [])]
        kb = [s[:6] + s[8:10] for s in b.get('spawns', [])]
        ka = [[k[0], k[1], k[2], k[3], k[4], k[5], k[6], k[7]] for k in ka]
        kb = [[k[0], k[1], k[2], k[3], k[4], k[5], k[6], k[7]] for k in kb]
        need(ka == kb, 'spawn sequence', name, ka[:4], kb[:4])
        for sa_, sb_ in zip(a.get('spawns', []), b.get('spawns', [])):
            need(abs((sa_[7]-sa_[6])-(sb_[7]-sb_[6])) < 1e-9, 'creation offset', name, sa_, sb_)
        if a.get('spawns'):
            report[name] = [[s[0], s[1], s[2], s[5], s[8], s[10], t[7], t[10]] for s, t in zip(a['spawns'], b['spawns'])]
    return report


def run(base_dir, new_dir, approved_path):
    table, chip = approved(approved_path)
    base, new = load(base_dir), load(new_dir)
    report = compare(base, new, table, chip)
    pulses = sum(1 for v in report.values() for s in v if s[2] == 'b258Ult')
    return dict(cases=len(base), withSpawns=len(report), qPulses=pulses,
                approved=dict(table=table, chip=chip, base=BASE_LIFE),
                columns=['view', 'tick', 'style', 'r', 'stage', 'baseEnd', 'newLife', 'newEnd'], spawns=report)


def self_test(base_dir, new_dir, approved_path):
    """Copy the real outputs, break one thing each, and require a rejection. The pristine pair must pass."""
    results = {}
    tmp = Path(tempfile.mkdtemp(prefix='delta-self-'))
    try:
        def fresh(tag):
            b, n = tmp/tag/'base', tmp/tag/'new'
            shutil.copytree(base_dir, b)
            shutil.copytree(new_dir, n)
            return b, n

        def edit(folder, case, fn):
            p = folder/f'{case}.json'
            d = json.loads(p.read_text())
            fn(d)
            p.write_text(json.dumps(d))

        def drop_cue(d, tick, r, shift=None, dup=False):
            """Remove (or delay / duplicate) one Q cue in both views, in the log and in the track."""
            n = len(d['track'])//2
            for vi, view in enumerate(('ally', 'enemy')):
                rec = next(s for s in d['spawns'] if s[0] == view and s[1] == tick and s[2] == 'b258Ult' and s[5] == r)
                end = rec[10] if rec[10] is not None else n
                rows = d['track'][vi*n:(vi+1)*n]
                for t in range(tick, end):
                    hit = next(j for j, v in enumerate(rows[t]) if isinstance(v, list) and v and v[0] == 'b258Ult'
                               and v[4] == r and abs(v[5]-(rec[6]-(t-tick)*STEP)) < 1e-6)
                    entry = rows[t][hit]
                    if dup:
                        rows[t].append(copy.deepcopy(entry))
                    else:
                        del rows[t][hit]
                    if shift and t+shift < n:
                        rows[t+shift].append(copy.deepcopy(entry))
                if dup:
                    d['spawns'].append(copy.deepcopy(rec))
                elif shift:
                    rec[1] += shift
                    if rec[10] is not None:
                        rec[10] = min(rec[10]+shift, n) if rec[10]+shift < n else None
                else:
                    d['spawns'].remove(rec)

        cases = {
            'empty new folder': lambda b, n: [p.unlink() for p in n.glob('*.json')],
            'missing case 360-QT-1': lambda b, n: (n/'360-QT-1.json').unlink(),
            'extra case 360-QZ-1': lambda b, n: shutil.copy(n/'360-QT-1.json', n/'360-QZ-1.json'),
            'missing case on both sides': lambda b, n: [(b/'656-Q-1.json').unlink(), (n/'656-Q-1.json').unlink()],
            'malformed json': lambda b, n: (n/'360-Q-1.json').write_text('{"track": ['),
            'second same-radius Q cue removed (QT t204)': lambda b, n: edit(n, '360-QT-1', lambda d: drop_cue(d, 204, 75)),
            'second same-radius Q cue removed from log only': lambda b, n: edit(n, '360-QT-1', lambda d: d['spawns'].remove(
                next(s for s in d['spawns'] if s[1] == 204 and s[2] == 'b258Ult'))),
            'Q cue delayed one tick (QT t204->205)': lambda b, n: edit(n, '360-QT-1', lambda d: drop_cue(d, 204, 75, shift=1)),
            'Q cue delayed one tick (Q t90->91)': lambda b, n: edit(n, '1280-Q-1', lambda d: drop_cue(d, 90, 115, shift=1)),
            'duplicate Q cue added (QT t150)': lambda b, n: edit(n, '360-QT-1', lambda d: drop_cue(d, 150, 75, dup=True)),
            'damage changed (HP in track)': lambda b, n: edit(n, '360-QM-1', lambda d: d['track'][150].__setitem__(0, d['track'][150][0]-1)),
            'damage changed (HP in states)': lambda b, n: edit(n, '360-QM-1', lambda d: d['states'][151].__setitem__(0, d['states'][151][0]-1)),
            'slow changed': lambda b, n: edit(n, '360-Q-1', lambda d: d['track'][40].__setitem__(14, d['track'][40][14]+.1)),
            'warning changed': lambda b, n: edit(n, '360-QT-1', lambda d: d['frames'][5].__setitem__('warnings', [])),
            'unapproved life (stage 1 0.50 s)': lambda b, n: edit(n, '360-Q-1', lambda d: [s.__setitem__(7, .5) for s in d['spawns'] if s[8] == 1]),
            'display outlasts its life': lambda b, n: edit(n, '360-Q-1', lambda d: [s.__setitem__(10, s[10]+1) for s in d['spawns'] if s[8] == 1 and s[10]]),
            'sliver lost (QM t150)': lambda b, n: edit(n, '360-QM-1', lambda d: d['spawns'].remove(
                next(s for s in d['spawns'] if s[2] == 'b319Fracture'))),
        }
        for tag, fn in cases.items():
            b, n = fresh(re.sub(r'\W+', '-', tag))
            fn(b, n)
            try:
                run(b, n, approved_path)
                results[tag] = 'ACCEPTED (test failed)'
            except Reject as e:
                results[tag] = 'rejected: ' + str(e)[:160]
        b, n = fresh('pristine')
        summary = run(b, n, approved_path)
        results['pristine 04T -> 04U'] = f"accepted: {summary['cases']} cases, {summary['qPulses']} Q pulses"
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    ok = all(v.startswith('rejected') for k, v in results.items() if not k.startswith('pristine')) \
        and results['pristine 04T -> 04U'].startswith('accepted')
    return ok, results


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('base', type=Path)
    ap.add_argument('new', type=Path)
    ap.add_argument('out', type=Path)
    ap.add_argument('--approved', type=Path, default=HERE.parents[2]/'b285-fx.js')
    ap.add_argument('--self-test', action='store_true')
    a = ap.parse_args()
    if a.self_test:
        ok, results = self_test(a.base, a.new, a.approved)
        a.out.write_text(json.dumps(dict(ok=ok, results=results), indent=1, ensure_ascii=False)+'\n')
        for k, v in results.items():
            print(f'{k:48} {v[:110]}')
        print('SELF-TEST', 'PASS' if ok else 'FAIL')
        sys.exit(0 if ok else 1)
    try:
        summary = run(a.base, a.new, a.approved)
    except Reject as e:
        print('REJECT', e)
        sys.exit(1)
    a.out.write_text(json.dumps(summary, indent=1)+'\n')
    print(summary['cases'], 'cases match outside approved Q visual life;', summary['qPulses'], 'Q pulses checked one by one')


if __name__ == '__main__':
    main()
