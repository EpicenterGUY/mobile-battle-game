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
        assert len(rows) == 70 and all('undefined' not in r and 'null' not in r for r in rows), rows
        # Phase 6 two axes: entry 1-3, mastery 2-5, every hero has both, legacy grade untouched.
        axes = page.evaluate("""()=>({p6:HERO.map((h,i)=>[heroEntryDifficulty(i),heroMasteryDifficulty(i)]),
          frozen:Object.isFrozen(HERO_DIFFICULTY_P6),keys:Object.keys(HERO_DIFFICULTY_P6)})""")
        assert axes['frozen'] and sorted(axes['keys']) == sorted(data['ids']), axes['keys']
        entry = [e for e, _ in axes['p6']]; mastery = [m for _, m in axes['p6']]
        assert all(isinstance(v, int) and 1 <= v <= 5 for v in entry + mastery), axes['p6']
        from collections import Counter
        assert sorted(Counter(entry).items()) == [(1, 14), (2, 38), (3, 18)], Counter(entry)
        assert sorted(Counter(mastery).items()) == [(2, 4), (3, 20), (4, 36), (5, 10)], Counter(mastery)
        by2 = dict(zip(data['ids'], axes['p6']))
        assert by2['ricochet'] == [2, 4] and by2['vantage'] == [2, 4], (by2['ricochet'], by2['vantage'])
        assert rows and all(('입문 ' in r and '숙련 ' in r) for r in rows), rows[:3]
        for sel, vals, idx in (('#codexEntry', (1, 2, 3), 0), ('#codexMastery', (2, 3, 4, 5), 1)):
            options = page.evaluate(f"()=>[...document.querySelectorAll('{sel} option')].map(o=>o.value).filter(v=>v!=='all')")
            assert [int(o) for o in options] == list(vals), (sel, options)
            total = 0
            for v in vals:
                page.select_option(sel, str(v))
                n = page.evaluate("()=>document.querySelectorAll('#codexList [data-codex-hero]').length")
                assert n == sum(p[idx] == v for p in axes['p6']), (sel, v, n)
                total += n
            assert total == 70, (sel, total)
            page.select_option(sel, 'all')
        page.select_option('#codexEntry', '1'); page.select_option('#codexMastery', '4')
        n = page.evaluate("()=>document.querySelectorAll('#codexList [data-codex-hero]').length")
        assert n == sum(p == [1, 4] for p in axes['p6']), n
        page.select_option('#codexEntry', 'all'); page.select_option('#codexMastery', 'all')
        for hid in RESTORED:
            i = data['ids'].index(hid)
            page.locator(f'#codexList [data-codex-hero="{i}"]').click()
            text = page.locator('.codexDifficulty').inner_text()
            e2, m2 = by2[hid]
            assert f"입문 {'●'*e2}" in text and f"숙련 {'●'*m2}" in text and f"기존 도감 등급 {byid[hid]}/5" in text and 'undefined' not in text and 'null' not in text, (hid, text)
        # A later description rewrite must not touch difficulty.
        after = page.evaluate("()=>{B124D_SUMMARY[28]=['a','b','c'];B124D_SUMMARY[0]=HERO[0].desc?.slice?.()||['x'];return [heroDifficulty(28),heroDifficulty(0)]}")
        assert after == [byid['ricochet'], byid[data['ids'][0]]], after
        assert not errors, errors
        print(width, height, 'two-axis difficulty 70/70 list, entry/mastery/combined filters, detail, legacy and rewrite OK', flush=True)


if __name__ == '__main__':
    with serve(ROOT) as url, sync_playwright() as pw, pw.chromium.launch(executable_path='/usr/bin/chromium') as browser:
        for size in [(1280, 800), (360, 840), (656, 728)]:
            check(browser, url, *size)
