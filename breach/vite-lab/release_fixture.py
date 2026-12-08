"""Non-publishing B297 -> B999 test-only release update.

Copies the verified dist, synchronizes version surfaces, then exercises the
existing title-update regression. B999 is only a temporary fixture; never publish it.
"""
import argparse
from contextlib import contextmanager
from functools import partial
from http.server import ThreadingHTTPServer
from pathlib import Path
from shutil import copytree
from tempfile import TemporaryDirectory
from threading import Thread
import sys
from playwright.sync_api import sync_playwright

LAB=Path(__file__).resolve().parent
sys.path.insert(0,str(LAB.parent/'tests'))
import browser_b296 as upgrade_test
from migration_check import FixtureHandler

FIXTURE='B999'
CACHE='breach-offline-v999-b999'

def replace_once(path,old,new):
    text=path.read_text(encoding='utf-8')
    assert text.count(old)==1,(path,old,text.count(old))
    path.write_text(text.replace(old,new,1),encoding='utf-8')

@contextmanager
def serve(root):
    handler=partial(FixtureHandler,directory=str(root))
    with ThreadingHTTPServer(('127.0.0.1',0),handler) as server:
        Thread(target=server.serve_forever,daemon=True).start()
        try:
            yield f'http://127.0.0.1:{server.server_port}/breach/'
        finally:
            FixtureHandler.offline.clear()
            server.shutdown()

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--reference',type=Path,required=True)
    parser.add_argument('--candidate',action='store_true',help='Test the exact prepared B297.1 release package')
    args=parser.parse_args()
    version='B297.1' if args.candidate else FIXTURE
    cache='breach-offline-v297.1-b297.1' if args.candidate else CACHE
    with TemporaryDirectory(prefix='breach-release-fixture-') as directory:
        root=Path(directory)
        target=root/'breach'
        if args.candidate:
            copytree(LAB/'.release/breach',target)
        else:
            copytree(LAB/'dist',target)
            replace_once(target/'index.html','name="breach-build" content="B297"','name="breach-build" content="B999"')
            replace_once(target/'index.html','?.content||"B297"','?.content||"B999"')
            replace_once(target/'sw.js',"const BUILD='B297';","const BUILD='B999';")
            replace_once(target/'sw.js',"breach-offline-v297-","breach-offline-v999-")
            replace_once(target/'manual.html','<section id="b297">','<section id="b999"><h2>B999 · 검증 전용</h2><p>공개하지 않는 테스트 버전.</p></section>\n<section id="b297">')
            replace_once(target/'ui/release-notes.js','  const releases = [',"  const releases = [\n    {version:'B999', kind:'검증', title:'검증 전용', notes:['공개하지 않는 테스트 버전.']},")
        assert (target/'input/rules.js').read_bytes()==(LAB/'.typed/input-rules.js').read_bytes()
        upgrade_test.ROOT=root
        upgrade_test.serve=serve
        with sync_playwright() as pw:
            browser=pw.chromium.launch()
            try:
                upgrade_test.upgrade(browser,args.reference.resolve(),
                  previous=('B297','breach-offline-v297-b297'),
                  target=(version,cache),
                  resources=('input/rules.js','ui/hud-match-view.js','ui/hud-combat-view.js','audio/tone-scheduler.js','settings/storage.js','effects/contact-cues.js','ui/release-notes.js'),
                  offline_switch=FixtureHandler.offline.set)
            finally:
                browser.close()
        print(f'{version} synchronized title, worker, manual, release notes and existing title update regression passed; no publishing',flush=True)

if __name__=='__main__':
    main()
