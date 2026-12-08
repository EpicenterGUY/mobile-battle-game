"""Exercise existing control and combat regression through Vite HTTP, not a mock."""
from contextlib import contextmanager
from pathlib import Path
import json
import os
import re
import sys
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tests'))
import browser_control_view as controls
import browser_regression as regression

@contextmanager
def fixed_server(base):
    yield base

def main():
    dev = 'http://127.0.0.1:5175/'
    prod = 'http://127.0.0.1:4175/'
    typed = os.environ.get('BREACH_TYPED_INPUT') != '0'
    build = re.search(r'name="breach-build" content="(B[0-9.]+)"', (Path(__file__).resolve().parents[1] / 'index.html').read_text(encoding='utf-8')).group(1)
    expected = (Path(__file__).resolve().parent / '.typed/input-rules.js' if typed else Path(__file__).resolve().parents[1] / 'input/rules.js').read_text(encoding='utf-8')
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        original = controls.serve
        baseline = controls.collect(browser, regression.ROOT)
        try:
            for url in (dev, prod):
                controls.serve = lambda root: fixed_server(url)
                with browser.new_context(service_workers='block') as context:
                    page = context.new_page()
                    page.goto(url + 'probe.html')
                    page.wait_for_function("document.querySelector('#probe').textContent==='Vite TypeScript ready'")
                    assert page.locator('#probe').get_attribute('data-build') == build
                    page.goto(url + 'index.html')
                    page.wait_for_function("typeof HERO!=='undefined' && HERO.length===70")
                    assert page.evaluate("BREACH_BUILD") == build
                    assert page.evaluate("async () => (await fetch('input/rules.js')).text()") == expected
                    assert page.evaluate("typeof physicalKey==='function' && physicalKey({code:'KeyA'})==='a' && typeof breachSetMove==='function'")
                    assert page.evaluate("Array.from(document.scripts).some(s=>s.src.endsWith('/input/rules.js'))")
                assert controls.collect(browser, regression.ROOT) == baseline, url
                print(json.dumps({'url':url,'roster':70,'dom':207,'tsProbe':True}),flush=True)
                try:
                    controls.offline(browser)
                except Exception:
                    # Inspect every precache URL and worker lifecycle in a fresh context.
                    with browser.new_context() as diagnostic:
                        page = diagnostic.new_page()
                        page.on('console', lambda msg: print('SW console:',msg.text,flush=True))
                        page.on('requestfailed', lambda req: print('SW request failed:',req.url,req.failure,flush=True))
                        page.goto(url + 'index.html')
                        result = page.evaluate("""async () => {
                          const sw = await fetch('sw.js');
                          const source = await sw.text();
                          const raw = source.match(/const resources\\s*=\\s*\\[([^\\]]*)\\];/);
                          const paths = raw ? raw[1].split(',').map(s=>s.trim().slice(1,-1)) : [];
                          const requests = await Promise.all(paths.map(async p=>{
                            try { const r=await fetch(p||'./',{cache:'reload'}); return [p,r.status,r.headers.get('content-type')]; }
                            catch(e){return [p,String(e)];}
                          }));
                          const registrations = (await navigator.serviceWorker.getRegistrations()).map(r=>({scope:r.scope,installing:r.installing?.state,waiting:r.waiting?.state,active:r.active?.state}));
                          return {url:location.href,worker:sw.status,registrations,controller:navigator.serviceWorker.controller?.state,requests};
                        }""")
                        print('OFFLINE_DIAGNOSTIC '+json.dumps(result),flush=True)
                    raise
                with browser.new_context() as context:
                    page = context.new_page()
                    page.goto(url + 'index.html')
                    page.wait_for_function("navigator.serviceWorker.controller")
                    context.set_offline(True)
                    assert page.evaluate("async () => (await fetch('input/rules.js')).text()") == expected
                    page.reload()
                    assert page.evaluate("typeof physicalKey==='function' && physicalKey({code:'Digit9'})==='9'")
                print(json.dumps({'url':url,'roster':70,'dom':207,'offline':True,'tsProbe':True,'typedInput':typed,'inputScriptBytesVerified':True}),flush=True)
            # Full original browser regression on the production preview.
            page = browser.new_page(viewport={'width':1280,'height':800})
            page.set_default_timeout(6500)
            errors = []
            page.on('pageerror', lambda e: errors.append(str(e)))
            regression.batch_inputs(page, prod, None)
            regression.earlier_interactions(page, prod, None)
            regression.roster_render(page)
            regression.labs_and_cache(page, prod, None)
            assert not errors, errors
            print('Original browser regression on Vite preview passed',flush=True)
        finally:
            controls.serve = original
            browser.close()

if __name__ == '__main__':
    main()
