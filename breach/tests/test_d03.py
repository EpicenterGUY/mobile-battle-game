"""Small deterministic checks for evidence handling, independent of browser execution."""
import sys
from pathlib import Path
import unittest

from browser_d03 import check

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
from gait_review.metrics import contacts, reversals


def sample(f,x,phase='ordinary',knee=0):
    leg=[0,-3,0,knee,-8,0,-20,phase=='fixed',phase,[x,750],[x+6,750]]
    return dict(f=f,ground=True,v=80,y=750,legs=[leg,leg])


class Diagnostics(unittest.TestCase):
    def test_empty(self):
        stats=contacts([sample(0,0)])['stats']
        for group in stats.values():
            self.assertEqual(group['pairs'],0)
            self.assertIsNone(group['p95'])

    def test_drag_not_plant(self):
        data=contacts([sample(i,x,p) for i,(x,p) in enumerate(
            [(2,'fixed'),(2,'fixed'),(4,'drag'),(7,'drag'),(10,'blend'),(11,'blend')])])
        self.assertEqual(data['stats']['fixed']['p95'],0)
        self.assertEqual(data['stats']['drag']['p95'],3)
        self.assertEqual(data['stats']['blend']['p95'],1)
        self.assertEqual(data['stats']['transition']['pairs'],4)
        self.assertEqual(data['runs'][0]['spanMs'],83.33)

    def test_gap_not_bridged(self):
        rows=[sample(f,f) for f in (1,2,3,5)]
        rows[1]['ground']=False
        self.assertEqual(contacts(rows)['stats']['all']['pairs'],0)

    def test_peak_and_return(self):
        rows=[sample(i,0,knee=x) for i,x in enumerate([0,20,1]+[1]*50)]
        r=reversals(rows)
        self.assertEqual((r['p95'],r['max'],r['frames']),(0,20,[0,1]))
        self.assertEqual(r['strongestReturn']['returnPx'],19)
        self.assertEqual(r['strongestReturn']['residual'],1)

    def test_wrong_input_rejected(self):
        for key in ('W','Space','fire','Q'):
            with self.assertRaises(AssertionError):
                check(key,dict(dx=5,vy=0,ground=True,cues=[],ult=False))


if __name__=='__main__':
    unittest.main()
