"""Measure edit-to-browser-reload latency; no HMR or AI token claim."""
import json
import os
from pathlib import Path
from statistics import median
from time import perf_counter
from playwright.sync_api import sync_playwright

LAB=Path(__file__).resolve().parent
TYPED=os.environ.get('BREACH_TYPED_INPUT')!='0'
SOURCE=LAB/'typed/input-rules.ts' if TYPED else LAB.parent/'input/rules.js'
URL='http://127.0.0.1:5175/'
MARK='__breachDevRefreshProbe'
def main():
    original=SOURCE.read_bytes()
    timings=[]
    with sync_playwright() as pw:
        browser=pw.chromium.launch()
        try:
            with browser.new_context(service_workers='block') as context:
                page=context.new_page()
                page.goto(URL+'index.html')
                page.wait_for_function("typeof physicalKey==='function'")
                assert page.evaluate(f"typeof {MARK}")=='undefined'
                for i in range(1,4):
                    start=perf_counter()
                    SOURCE.write_bytes(original+f'\nvar {MARK} = {i};\n'.encode())
                    page.reload()
                    assert page.evaluate(MARK)==i
                    assert page.evaluate("physicalKey({code:'KeyA'})")=='a'
                    timings.append(round((perf_counter()-start)*1000,2))
                SOURCE.write_bytes(original)
                page.reload()
                assert page.evaluate(f"typeof {MARK}")=='undefined'
                assert page.evaluate("physicalKey({code:'Digit9'})")=='9'
        finally:
            SOURCE.write_bytes(original)
            browser.close()
    result={'typedInput':TYPED,'samplesMs':timings,'medianMs':median(timings),'method':'edit + explicit browser reload; service worker blocked'}
    print('DEV_REFRESH '+json.dumps(result),flush=True)
    (LAB/'dev-refresh-evidence.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')

if __name__=='__main__':
    main()
