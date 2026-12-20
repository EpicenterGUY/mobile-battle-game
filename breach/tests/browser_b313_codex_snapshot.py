"""Read-only diagnostic of the current roster, list, detail and difficulty filter."""
import json
from browser_b309_lens_compare import ROOT, serve, sync_playwright, FREEZE_LOOP

with sync_playwright() as pw, pw.chromium.launch(executable_path='/usr/bin/chromium') as browser, serve(ROOT) as url:
    page=browser.new_page()
    page.add_init_script(FREEZE_LOOP)
    page.goto(url)
    result=page.evaluate("""()=>{
      b124dRender(true);
      const ids=()=>[...document.querySelectorAll('[data-codex-hero]')].map(b=>+b.dataset.codexHero);
      const rows=ids().map(i=>{
        const row=document.querySelector('[data-codex-hero="'+i+'"]');
        row.click();
        return [i+1,HERO[i].ko,B124D_SUMMARY[i][3],row.querySelector('small').textContent,
          document.querySelector('.codexDifficulty').textContent];
      });
      const select=$('codexDifficulty'),filters={};
      for(const opt of select.options){
        select.value=opt.value;select.dispatchEvent(new Event('change'));
        filters[opt.value]=ids().map(i=>i+1);
      }
      return {rows,filters};
    }""")
    assert len(result['rows'])==70
    print(json.dumps(result,ensure_ascii=False,indent=1))
