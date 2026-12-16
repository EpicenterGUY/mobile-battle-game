"""Codex difficulty is hero metadata (HERO_DIFFICULTY), independent of description rows.
Checks all 70 heroes through the real codex list, filter and detail, and that rewriting a
description row (as later batches did) no longer erases a difficulty."""
from playwright.sync_api import sync_playwright
from browser_quality import serve
from browser_regression import ROOT

RESTORED = ['ignis', 'chronos', 'vantage', 'anchor', 'ricochet', 'meridian', 'caliber',
            'tecton', 'suture', 'glacier', 'inertia', 'switchback', 'colossus']


def check(browser, url, width, height):
    touch = width != 1280
    with browser.new_context(viewport=dict(width=width, height=height), is_mobile=touch, has_touch=touch) as context:
        page = context.new_page()
        errors = []
        page.on('pageerror', lambda error: errors.append(str(error)))
        page.goto(url)
        page.locator('#btCodex').click()
        data = page.evaluate("""()=>({ids:HERO.map(h=>h.id),keys:Object.keys(HERO_DIFFICULTY),
          values:HERO.map((h,i)=>heroDifficulty(i)),frozen:Object.isFrozen(HERO_DIFFICULTY)})""")
        assert len(data['ids']) == 70 and sorted(data['keys']) == sorted(data['ids']) and data['frozen'], data
        assert all(isinstance(v, int) and 1 <= v <= 5 for v in data['values']), data['values']
        byid = dict(zip(data['ids'], data['values']))
        assert all(byid[h] for h in RESTORED)
        rows = page.evaluate("()=>[...document.querySelectorAll('#codexList [data-codex-hero] small')].map(s=>s.textContent)")
        assert len(rows) == 70 and all(r.endswith('/5') and 'undefined' not in r and 'null' not in r for r in rows), rows
        total = 0
        levels = page.evaluate("()=>[...document.querySelectorAll('#codexDifficulty option')].map(o=>o.value).filter(v=>v!=='all')")
        assert all(int(l) in range(1, 6) for l in levels) and set(data['values']) <= {int(l) for l in levels}, (levels, set(data['values']))
        for level in levels:
            page.select_option('#codexDifficulty', level)
            n = page.evaluate("()=>document.querySelectorAll('#codexList [data-codex-hero]').length")
            assert n == sum(v == int(level) for v in data['values']), (level, n)
            total += n
        assert total == 70, total
        page.select_option('#codexDifficulty', 'all')
        for hid in RESTORED:
            i = data['ids'].index(hid)
            page.locator(f'#codexList [data-codex-hero="{i}"]').click()
            text = page.locator('.codexDifficulty').inner_text()
            assert f"{byid[hid]}/5" in text and 'undefined' not in text, (hid, text)
        # A later description rewrite must not touch difficulty.
        after = page.evaluate("()=>{B124D_SUMMARY[28]=['a','b','c'];B124D_SUMMARY[0]=HERO[0].desc?.slice?.()||['x'];return [heroDifficulty(28),heroDifficulty(0)]}")
        assert after == [byid['ricochet'], byid[data['ids'][0]]], after
        assert not errors, errors
        print(width, height, 'difficulty 70/70 codex list, filter, detail and rewrite OK', flush=True)


if __name__ == '__main__':
    with serve(ROOT) as url, sync_playwright() as pw, pw.chromium.launch(executable_path='/usr/bin/chromium') as browser:
        for size in [(1280, 800), (360, 840), (656, 728)]:
            check(browser, url, *size)
