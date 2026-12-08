"""Verify release package and installed files without publishing or touching Git refs."""
import argparse
import hashlib
import json
from pathlib import Path
from shutil import copyfile

LAB=Path(__file__).resolve().parent
PACKAGE=LAB/'.release'
GAME=LAB.parent
def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def main():
    p=argparse.ArgumentParser(description=__doc__)
    mode=p.add_mutually_exclusive_group(required=True)
    mode.add_argument('--install-for-ci',action='store_true')
    mode.add_argument('--check-installed',action='store_true')
    a=p.parse_args()
    m=json.loads((PACKAGE/'manifest.json').read_text(encoding='utf-8'))
    assert m['version']=='B297.1' and m['status']=='candidate_not_published'
    names=set(m['files'])
    assert len(names)==42
    assert names=={str(f.relative_to(PACKAGE/'breach')) for f in (PACKAGE/'breach').rglob('*') if f.is_file()}
    for n,entry in m['files'].items():
        assert not Path(n).is_absolute() and '..' not in Path(n).parts,n
        path=PACKAGE/'breach'/n
        assert sha(path)==entry['sha256'] and path.stat().st_size==entry['bytes'],n
    if a.install_for_ci:
        import os
        assert os.environ.get('CI')=='true','installation allowed only in disposable CI checkout'
        for n in names:
            target=GAME/n
            assert target.is_file(),n
            copyfile(PACKAGE/'breach'/n,target)
    for n,entry in m['files'].items():
        assert sha(GAME/n)==entry['sha256'],n
    print(json.dumps({'version':m['version'],'verifiedFiles':len(names),'installedBytesMatch':True,'published':False}),flush=True)
if __name__=='__main__':
    main()
