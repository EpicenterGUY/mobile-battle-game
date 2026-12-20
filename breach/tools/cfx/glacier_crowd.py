"""Glacier 04R crowd, hostile view and standard B/S control samples."""
import sys
import glacier_frames as g

if __name__=='__main__':
    g.VIEWS.update(mixed=(360,840,3))
    original=g.probe
    g.probe=lambda:original().replace("cast.endsWith('M')&&[0,8,30,90,150].includes(i)","false")
    q='QM' if 'mixed' in sys.argv else 'Q'
    g.CASES={'EM':(215,53,[0,8,13,20]),q:(215,202,[12,30,75,90,99,143,150,160])}
    if 'low' in sys.argv:
        g.CASES.update(B=(215,47,[1,10,19,24]),S=(215,61,[4,13,17,25,36]))
    g.main()
