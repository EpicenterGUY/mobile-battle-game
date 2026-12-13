"""Actual pointer paths after pausing and after a result. No synthetic DOM clicks."""
from playwright.sync_api import sync_playwright
from browser_quality import serve
from browser_regression import ROOT


def check(browser, url, width, height):
    touch = width != 1280
    with browser.new_context(viewport=dict(width=width, height=height),
                             is_mobile=touch, has_touch=touch) as context:
        page = context.new_page()
        errors = []
        page.on('pageerror', lambda error: errors.append(str(error)))
        page.goto(url)

        def press(button):
            locator = page.locator('#' + button)
            if touch:
                locator.tap()
            else:
                locator.click()

        def back():
            press('btBack')
            page.locator('#btEnter').wait_for(state='visible', timeout=5000)
            page.keyboard.press('Escape')
            assert page.evaluate("!$('breachTitle').hidden && $('menu').hidden && $('hud').hidden")

        def routes():
            for button, tab in [('btLab', 'utility'), ('btCodex', 'codex'),
                                ('btSettings', 'utility'), ('btEnter', 'operative')]:
                press(button)
                if button == 'btSettings':
                    assert page.locator('#settingsPanel').is_visible()
                    press('settingsClose')
                assert page.evaluate("tab => !$('menu').hidden && deckTab===tab", tab), button
                back()
            press('btTraining')
            assert page.evaluate("deckTab==='deploy' && deckMode==='practice'")

        press('btTraining')
        press('start')
        page.wait_for_function('running && !paused && elapsed>.1')
        assert page.evaluate('!btShow()')
        for _ in range(2):
            press('pause')
            clock = page.evaluate('elapsed')
            back()
            routes()
            assert page.evaluate("t => paused && running && elapsed===t && !firing && !keys.size", clock)
            press('resume')
            page.wait_for_function('t => running && !paused && elapsed>t', arg=clock)
        # Enter the real results handler without waiting a full round.
        page.evaluate("end()")
        press('lobby')
        back()
        routes()
        press('start')
        page.wait_for_function('running && !paused && !finished && elapsed>.1')
        assert not errors, errors
        print(width, height, 'pause x2 / result / all five routes / restart OK', flush=True)


if __name__ == '__main__':
    with serve(ROOT) as url, sync_playwright() as pw, pw.chromium.launch(executable_path='/usr/bin/chromium') as browser:
        for size in [(1280, 800), (360, 840), (656, 728)]:
            check(browser, url, *size)
