"""Produce a non-publishing B297.1 candidate from the verified typed Vite dist."""
import hashlib
import json
import re
from pathlib import Path
from shutil import copyfile

LAB=Path(__file__).resolve().parent
DIST=LAB/'dist'
OUT=LAB/'.release'
VERSION='B297.1'
CACHE='breach-offline-v297.1-b297.1'

def replace_once(path,old,new):
    text=path.read_text(encoding='utf-8')
    assert text.count(old)==1,(path,old,text.count(old))
    path.write_text(text.replace(old,new,1),encoding='utf-8')

def main():
    source=(DIST/'sw.js').read_text(encoding='utf-8')
    match=re.search(r'const resources\s*=\s*\[([^\]]*)\];',source)
    assert match
    parts=[p.strip() for p in match.group(1).split(',')]
    assert all(re.fullmatch(r"'[a-zA-Z0-9_./-]*'",p) for p in parts)
    names=sorted({p[1:-1] for p in parts if p!="''"}|{'sw.js'})
    assert len(names)==42 and 'index.html' in names
    assert all(not p.startswith('/') and '..' not in Path(p).parts for p in names)
    assert (DIST/'input/rules.js').read_bytes()==(LAB/'.typed/input-rules.js').read_bytes()
    # Fail rather than silently overwrite an existing release candidate.
    OUT.mkdir(exist_ok=False)
    target=OUT/'breach'
    for name in names:
        dest=target/name
        dest.parent.mkdir(parents=True,exist_ok=True)
        copyfile(DIST/name,dest)
    replace_once(target/'index.html','name="breach-build" content="B297"','name="breach-build" content="B297.1"')
    replace_once(target/'index.html','?.content||"B297"','?.content||"B297.1"')
    replace_once(target/'sw.js',"const BUILD='B297';","const BUILD='B297.1';")
    replace_once(target/'sw.js',"breach-offline-v297-","breach-offline-v297.1-")
    replace_once(target/'manual.html','<section id="b297">','<section id="b297-1"><h2>B297.1 · 엔진 구조 및 개발 기반</h2><p>공용 접촉 효과, 음향, 설정, 입력 및 HUD를 분리했습니다. 기존 캐릭터와 전투 규칙을 유지하며 입력 정책의 TypeScript 전환 기반을 마련했습니다.</p></section>\n<section id="b297">')
    replace_once(target/'ui/release-notes.js','  const releases = [',"  const releases = [\n    {version:'B297.1', kind:'엔진 구조', title:'공용 엔진 모듈 및 개발 기반', notes:['공용 접촉 효과, 음향, 설정, 입력 및 HUD 코드를 분리했습니다.','기존 캐릭터 구성과 전투 규칙을 유지합니다.','입력 정책을 TypeScript 기반으로 전환했습니다.']},")
    changed={n for n in names if (target/n).read_bytes()!=(DIST/n).read_bytes()}
    assert changed=={'index.html','sw.js','manual.html','ui/release-notes.js'},changed
    manifest={'version':VERSION,'cache':CACHE,'status':'candidate_not_published','files':{n:{'bytes':(target/n).stat().st_size,'sha256':hashlib.sha256((target/n).read_bytes()).hexdigest()} for n in names}}
    (OUT/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({'version':VERSION,'runtimeFiles':len(names),'unchangedFromVerifiedDist':len(names)-len(changed),'status':'candidate_not_published'}),flush=True)

if __name__=='__main__':
    main()
