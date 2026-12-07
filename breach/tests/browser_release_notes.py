"""Player-facing release-notes smoke test; actual game page and fresh offline cache."""
from playwright.sync_api import sync_playwright
from browser_quality import serve
from browser_regression import ROOT

def open_and_check(page, selector, expected):
    page.locator(selector).click()
    dialog=page.locator("#breachReleaseNotes")
    assert dialog.is_visible()
    assert dialog.evaluate("(el)=>el.open && el.matches(':modal')")
    assert dialog.locator(".brn-entry").count()==8
    assert dialog.locator(".brn-entry").first.get_attribute("data-version")==expected
    assert "런타임 B294" in dialog.locator("[data-version=B295]").inner_text()
    assert "B297" not in dialog.inner_text()
    assert dialog.evaluate("(el)=>{const r=el.getBoundingClientRect();return r.left>=0 && r.right<=innerWidth+1 && r.top>=0 && r.bottom<=innerHeight+1}")
    assert dialog.locator(".brn-body").evaluate("(el)=>{el.scrollTop=el.scrollHeight;return el.scrollHeight<=el.clientHeight || el.scrollTop>0}")
    dialog.get_by_role("button",name="닫기",exact=True).click()
    assert not dialog.is_visible()
    assert page.locator(selector).evaluate("(el)=>document.activeElement===el")

with serve(ROOT) as url, sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path="/usr/bin/chromium")
    try:
        for width,height in ((1280,800),(411,960),(960,411),(768,841),(841,768)):
            with browser.new_context(viewport={"width":width,"height":height},has_touch=width!=1280) as context:
                page=context.new_page()
                errors=[]
                page.on("pageerror",lambda error:errors.append(str(error)))
                page.goto(url)
                open_and_check(page,"#btReleaseNotes","B296")
                page.locator("#btReleaseNotes").count()
                page.locator("#btReleaseNotes").is_visible()
                page.locator("#btReleaseNotes").count()
                page.locator("#btReleaseNotes").is_visible()
                page.locator("#btReleaseNotes").count()
                page.locator("#btReleaseNotes").is_visible()
                page.locator("#btEnter").click()
                page.locator('[data-deck="utility"]').click()
                open_and_check(page,"#lobbyReleaseNotes","B296")
                assert not errors, errors
                print(f"viewport {width}x{height}: PASS",flush=True)
        with browser.new_context(viewport={"width":960,"height":411}) as context:
            page=context.new_page()
            page.goto(url)
            page.evaluate("navigator.serviceWorker.ready")
            page.wait_for_function("navigator.serviceWorker.controller !== null")
            assert page.evaluate("async()=>!!(await caches.match(new URL('ui/release-notes.js',location.href)))")
            context.set_offline(True)
            page.reload()
            open_and_check(page,"#btReleaseNotes","B296")
            print("offline release notes: PASS",flush=True)
    finally:
        browser.close()
