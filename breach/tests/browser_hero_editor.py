"""Browser round-trip for the local, design-only hero editor."""
import functools
import http.server
import json
import tempfile
import subprocess
import sys
import threading
from pathlib import Path

from playwright.sync_api import sync_playwright, expect

ROOT=Path(__file__).resolve().parents[2]


def main():
    handler=functools.partial(http.server.SimpleHTTPRequestHandler,directory=str(ROOT))
    server=http.server.ThreadingHTTPServer(("127.0.0.1",0),handler)
    threading.Thread(target=server.serve_forever,daemon=True).start()
    try:
        with tempfile.TemporaryDirectory() as tmp,sync_playwright() as pw:
            work=Path(tmp)
            draft=json.loads((ROOT/"breach/standards/hero.template.json").read_text(encoding="utf-8"))
            draft["identity"].update(id="rupture",legacyIndex=0,name="Fixture",localizedName="검수용",difficulty="unverified")
            draft["stats"]["health"]=None
            path=work/"draft.json"
            path.write_text(json.dumps(draft),encoding="utf-8")
            browser=pw.chromium.launch()
            try:
                page=browser.new_page(viewport={"width":390,"height":844},accept_downloads=True)
                errors=[]
                page.on("pageerror",lambda exc:errors.append(str(exc)))
                page.goto(f"http://127.0.0.1:{server.server_port}/breach/tools/hero-editor.html")
                expect(page.locator("#file")).to_be_enabled()
                for target in ("motion-lab.html","fx-lab.html","ultimate-lab.html"):
                    expect(page.locator(f'a[href="../{target}"]')).to_have_count(1)
                    assert (ROOT/"breach"/target).is_file()
                page.locator("#file").set_input_files(str(path))
                expect(page.locator("#identity")).to_contain_text("rupture")
                expect(page.locator('[data-field="stats.health"]')).to_have_value("")
                expect(page.locator("#proposal")).to_be_disabled()
                page.locator('[data-field="stats.health"]').fill("175")
                expect(page.locator("#change-count")).to_contain_text("1개 변경")
                expect(page.locator("#change-list")).to_have_text("stats.health")
                page.locator('[data-field="stats.health"]').fill("")
                expect(page.locator("#proposal")).to_be_disabled()
                page.locator('[data-field="stats.health"]').fill("175")
                page.get_by_role("button",name="기본 정보",exact=True).click()
                expect(page.locator('[data-field="identity.id"]')).to_be_disabled()
                expect(page.locator('[data-field="identity.legacyIndex"]')).to_be_disabled()
                page.get_by_role("button",name="전투·스킬",exact=True).click()
                actions=page.locator('[data-field="combat.actions"]')
                actions.fill("[")
                expect(page.locator("#export")).to_be_disabled()
                expect(page.locator("#proposal")).to_be_disabled()
                page.get_by_role("button",name="능력치",exact=True).click()
                expect(page.locator("#heading")).to_have_text("전투·스킬")
                actions.fill(json.dumps(draft["combat"]["actions"]))
                expect(page.locator("#export")).to_be_enabled()
                page.get_by_role("button",name="검수 기록",exact=True).click()
                expect(page.locator('[data-field="evidence.status"]')).to_be_disabled()
                with page.expect_download() as proposal_info:
                    page.locator("#proposal").click()
                proposal_file=work/"proposal.json"
                proposal_info.value.save_as(proposal_file)
                proposal=json.loads(proposal_file.read_text(encoding="utf-8"))
                assert proposal["status"]=="review-only" and proposal["hero"]=="rupture"
                assert proposal["changes"]==[{"path":["stats","health"],"beforePresent":True,"afterPresent":True,"before":None,"after":175}]
                with page.expect_download() as info:
                    page.locator("#export").click()
                output=work/"export.json"
                info.value.save_as(output)
                result=json.loads(output.read_text(encoding="utf-8"))
                draft["stats"]["health"]=175
                assert result==draft
                verified=subprocess.check_output([sys.executable,str(ROOT/'breach/tools/hero_proposal.py'),'--original',str(path),'--edited',str(output),'--proposal',str(proposal_file)],text=True,encoding='utf-8')
                assert json.loads(verified)['state']=='EXACT_DRAFT_DIFF'
                bad={**draft,"identity":{**draft["identity"],"legacyIndex":1}}
                bad_path=work/"wrong-slot.json"
                bad_path.write_text(json.dumps(bad),encoding="utf-8")
                page.once("dialog",lambda d:d.accept())
                page.locator("#file").set_input_files(str(bad_path))
                expect(page.locator("#status")).to_contain_text("가져오기 실패")
                assert not errors,errors
                page.once("dialog",lambda d:d.accept())
                page.locator("#file").set_input_files(str(path))
                expect(page.locator('[data-field="stats.health"]')).to_have_value("")
                expect(page.locator("#proposal")).to_be_disabled()
                assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
                page.goto(f"http://127.0.0.1:{server.server_port}/breach/tools/hero-brief.html")
                expect(page.locator("#hero")).to_be_enabled()
                expect(page.locator("#hero option")).to_have_count(71)
                expect(page.locator("#save")).to_be_disabled()
                page.locator("#hero").select_option("rupture")
                page.locator("#concept").fill("대검 모션 개선")
                page.locator("#spectacle").fill("9")
                with page.expect_download() as brief_info:
                    page.locator("#save").click()
                brief_path=work/"brief.json"
                brief_info.value.save_as(brief_path)
                brief=json.loads(brief_path.read_text(encoding="utf-8"))
                assert brief["target"]=={"id":"rupture","legacyIndex":0}
                assert brief["concept"]=="대검 모션 개선" and brief["preferences"]["spectacle"]==9
                assert brief["preferences"]["mobility"] is None and brief["status"]=="review-only"
                verified=json.loads(subprocess.check_output([sys.executable,str(ROOT/"breach/tools/hero_brief.py"),str(brief_path)],text=True,encoding="utf-8"))
                assert verified["state"]=="REVIEW_ONLY" and verified["target"]==brief["target"]
                assert not errors,errors
                assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
                print("PASS concept brief: roster, required fields, optional preferences and export")
                print("PASS editor: incomplete input, locked identity/status, invalid JSON, exact round-trip, rejected slot, mobile width")
            finally:
                browser.close()
    finally:
        server.shutdown()
        server.server_close()


if __name__=="__main__":
    main()
