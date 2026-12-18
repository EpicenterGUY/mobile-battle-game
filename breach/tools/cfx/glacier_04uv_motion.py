"""04U-V: browser_b312_motion_survey for Glacier Q over the whole lengthened life.

The survey samples ticks 0..66 (hit 1 only). This wrapper reuses it unchanged except for:
Q only, ticks 0..270 (all pulses incl. the transcend t204 re-freeze and its 0.56 s tail),
up to 24 tracked instances (every Q cue and sliver gets its own centroid track), all itracks
returned, and --transcend. Gates and formulas are the survey's own.
Usage: glacier_04uv_motion.py [--transcend] -- <survey args: --root R --out O --only 38 --full --every 4>
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'tests'))
import browser_b312_motion_survey as m  # noqa: E402

args = sys.argv[1:]
trans = '--transcend' in args
args = [a for a in args if a not in ('--transcend', '--')]
for old, new in [("for(const cast of ['B','S','E','Q'])", "for(const cast of ['Q'])"),
                 ('for(let i=0;i<=66;i++)', 'for(let i=0;i<=270;i++)'),
                 ('inst.size<8', 'inst.size<24'),
                 ('[...inst].slice(0,4)', '[...inst]'),
                 ('transcend:false', f'transcend:{str(trans).lower()}')]:
    assert m.SURVEY.count(old) == 1, old
    m.SURVEY = m.SURVEY.replace(old, new)
sys.argv = [sys.argv[0]] + args
m.main()
