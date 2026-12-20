"""Supplement to browser_b313_roster. Use --case bow or close and a separate output folder."""
import argparse
import sys
import browser_b313_roster as roster

def bow():
    old = "clearInput();aimAt(a,p);if(cast==='B'){firing=i<38;"
    assert roster.PROBE.count(old) == 1
    roster.PROBE = roster.PROBE.replace(old, """
    if(id!==15||cast!=='B'||i===0)clearInput();
    aimAt(a,p);
    if(cast==='B'){
        firing=i<38;
        if(id===15&&i===0)b207Begin(a);
        if(id===15&&i===38)b207Release(a,true);
    """)
    roster.TICKS['B'] = [0,8,20,36,38,39,41,43,46,52,66]

if __name__ == '__main__':
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument('--case', required=True, choices=['bow', 'close'])
    args, rest = parser.parse_known_args()
    if args.case == 'bow':
        bow()
        numbers = [16]
    else:
        numbers = [17, 23]
        anchor = 'place(b,a.x+side*(dist||300))'
        assert roster.PROBE.count(anchor) == 1
        roster.PROBE = roster.PROBE.replace(anchor, "place(b,a.x+side*(cast==='B'?55:dist))")
        original = roster.lens.sheet
        def label(path, title, rows, shrink):
            original(path,title,[(name.replace('B 90px','B 55px'),row) for name,row in rows],shrink)
        roster.lens.sheet = label
    for n in numbers:
        sys.argv = [sys.argv[0], *rest, '--first', str(n), '--last', str(n)]
        roster.main()
