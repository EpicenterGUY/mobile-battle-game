"""Candidate-only installed-cache upgrade at the GitHub Pages-style subpath.

The cache revision is deliberately a fixture, not a released build number.
This checks the worker lifecycle and saved data, not the title's build UI.
"""
import argparse
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from shutil import copytree
from tempfile import TemporaryDirectory
from threading import Thread
import sys
from threading import Event
import socket
from playwright.sync_api import sync_playwright

LAB=Path(__file__).resolve().parent
sys.path.insert(0,str(LAB.parent/'tests'))
from browser_b296 import SAVE_PROFILE, READ_SAVE
from browser_regression import select_hero

class FixtureHandler(SimpleHTTPRequestHandler):
    # Disable HTTP validators for the temporary symlink-swapped fixture.
    # Playwright's offline emulation may not block service worker network I/O.
    # A server-side cut also proves that cached execution is genuinely offline.
    offline = Event()

    def do_GET(self):
        if self.offline.is_set():
            self.close_connection=True
            try:
                self.connection.shutdown(socket.SHUT_RDWR)
            except OSError:
                pass
            self.connection.close()
            return
        super().do_GET()

    def send_head(self):
        if 'If-Modified-Since' in self.headers:
            del self.headers['If-Modified-Since']
        return super().send_head()

    def end_headers(self):
        self.send_header('Cache-Control','no-store')
        super().end_headers()

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--reference',type=Path,required=True)
    args=parser.parse_args()
    expected=(LAB/'.typed/input-rules.js').read_text(encoding='utf-8')
    with TemporaryDirectory(prefix='breach-vite-upgrade-') as directory:
        root=Path(directory)
        parent=root/'mobile-battle-game'
        parent.mkdir()
        site=parent/'breach'
        site.symlink_to(args.reference.resolve()/'breach',target_is_directory=True)
        target=root/'candidate'
        copytree(LAB/'dist',target)
        worker=target/'sw.js'
        old=worker.read_text(encoding='utf-8')
        new=old.replace("breach-offline-v297-","breach-offline-v297-tsfixture-")
        assert new!=old,'fixture cache revision missing'
        worker.write_text(new,encoding='utf-8')
        handler=partial(FixtureHandler,directory=str(root))
        with ThreadingHTTPServer(('127.0.0.1',0),handler) as server:
            Thread(target=server.serve_forever,daemon=True).start()
            try:
                url=f'http://127.0.0.1:{server.server_port}/mobile-battle-game/breach/'
                with sync_playwright() as pw:
                    browser=pw.chromium.launch()
                    with browser.new_context() as context:
                        page=context.new_page()
                        errors=[]
                        page.on('pageerror',lambda e:errors.append(str(e)))
                        page.goto(url)
                        page.wait_for_function("typeof BREACH_BUILD!=='undefined' && BREACH_BUILD==='B297' && navigator.serviceWorker.controller")
                        old_caches=page.evaluate("async()=> (await caches.keys()).filter(k=>k.startsWith('breach-offline-'))")
                        assert len(old_caches)==1,old_caches
                        page.evaluate(SAVE_PROFILE)
                        page.reload()
                        page.wait_for_function("navigator.serviceWorker.controller")
                        saved=page.evaluate(READ_SAVE)
                        assert len(saved['roster'])==70 and saved['selected']=='switchback',saved
                        assert saved['controls']==['u',77] and saved['lab']['transcend'],saved
                        assert saved['reduced'] and not saved['sound'],saved
                        next_site=parent/'next'
                        next_site.symlink_to(target,target_is_directory=True)
                        next_site.replace(site)
                        assert page.evaluate("async()=> (await (await fetch('sw.js',{cache:'no-store'})).text()).includes('tsfixture')")
                        page.evaluate("""async()=> {
                          const r=await navigator.serviceWorker.getRegistration();
                          window.__oldMigrationWorker=navigator.serviceWorker.controller;
                          await r.update();
                        }""")
                        page.wait_for_function("""async()=> {
                          const r=await navigator.serviceWorker.getRegistration();
                          if(r.waiting)r.waiting.postMessage({type:'BREACH_SKIP_WAITING'});
                          const names=(await caches.keys()).filter(k=>k.startsWith('breach-offline-'));
                          if (!r.active || r.active.state!=='activated' || !navigator.serviceWorker.controller || navigator.serviceWorker.controller===window.__oldMigrationWorker) return false;
                          if (names.length!==1 || !names[0].includes('tsfixture')) return false;
                          const cache=await caches.open(names[0]);
                          return !!(await cache.match(new URL('input/rules.js',location.href).href));
                        }""")
                        page.reload()
                        page.wait_for_function("navigator.serviceWorker.controller && navigator.serviceWorker.controller.state==='activated'")
                        assert page.evaluate(READ_SAVE)==saved
                        assert page.evaluate("async()=> (await fetch('input/rules.js')).text()")==expected
                        assert page.evaluate("""async()=> {
                          const names=(await caches.keys()).filter(k=>k.startsWith('breach-offline-'));
                          if(names.length!==1 || !names[0].includes('tsfixture')) throw Error('Unexpected caches: '+names);
                          const cache=await caches.open(names[0]);
                          const match=await cache.match(new URL('input/rules.js',location.href).href);
                          if(!match)throw Error('Missing input in '+names[0]+': '+(await cache.keys()).map(r=>r.url).join(','));
                          return await match.text();
                        }""")==expected
                        FixtureHandler.offline.set()
                        context.set_offline(True)
                        response=page.reload()
                        assert response and response.ok and response.from_service_worker
                        assert page.evaluate(READ_SAVE)==saved
                        assert page.evaluate("typeof physicalKey==='function' && physicalKey({code:'KeyZ'})==='z'")
                        assert page.evaluate("async()=> (await fetch('input/rules.js')).text()")==expected
                        select_hero(page,0)
                        assert not errors,errors
                        print('Subpath B297 installed-cache fixture: old cache replaced, saved profile preserved, typed input bytes online/offline and practice entry passed',flush=True)
                    browser.close()
            finally:
                FixtureHandler.offline.clear()
                server.shutdown()

if __name__=='__main__':
    main()
