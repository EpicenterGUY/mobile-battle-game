"""Title buttons must be the topmost element at their own centre after every route that
returns to the title (fresh load, result, rotation, background return, settings).
Catches invisible overlays that would make a visible title button ignore taps."""
from playwright.sync_api import sync_playwright
from browser_quality import serve
from browser_regression import ROOT

BUTTONS = ['btEnter', 'btTraining', 'btSettings', 'btLab', 'btCodex']
PROBE = """ids=>ids.map(id=>{const el=document.getElementById(id);if(!el)return [id,'missing'];
const r=el.getBoundingClientRect();if(!r.width||!r.height)return [id,'zero'];
const top=document.elementFromPoint(r.left+r.width/2,r.top+r.height/2);
return [id,top&&(top===el||el.contains(top))?'ok':(top?(top.id||top.tagName):'none')];})"""


def probe(page, label):
    bad = [v for v in page.evaluate(PROBE, BUTTONS) if v[1] != 'ok']
    assert not bad, (label, bad)


def check(browser, url, width, height):
    touch = width != 1280
    with browser.new_context(viewport=dict(width=width, height=height), is_mobile=touch, has_touch=touch) as context:
        page = context.new_page()
        errors = []
        page.on('pageerror', lambda error: errors.append(str(error)))
        page.goto(url)
        page.locator('#btEnter').wait_for(state='visible')
        probe(page, 'fresh')
        page.locator('#btTraining').click()
        page.locator('#start').click()
        page.wait_for_function('running && elapsed>.2')
        page.evaluate('end()')
        page.locator('#lobby').click()
        page.locator('#btBack').click()
        probe(page, 'after result')
        page.set_viewport_size(dict(width=height, height=width))
        probe(page, 'rotated')
        page.set_viewport_size(dict(width=width, height=height))
        page.evaluate("document.dispatchEvent(new Event('visibilitychange'));dispatchEvent(new Event('pageshow'))")
        probe(page, 'background return')
        page.locator('#btSettings').click()
        page.locator('#settingsClose').click()
        page.locator('#btBack').click()
        probe(page, 'after settings')
        assert not errors, errors
        print(width, height, 'title hit test: 5 buttons x 5 routes OK', flush=True)


if __name__ == '__main__':
    with serve(ROOT) as url, sync_playwright() as pw, pw.chromium.launch(executable_path='/usr/bin/chromium') as browser:
        for size in [(1280, 800), (360, 840), (656, 728), (884, 1104)]:
            check(browser, url, *size)
