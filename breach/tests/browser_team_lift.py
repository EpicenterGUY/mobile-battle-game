"""Controlled relay mechanics vs native unassisted jump, not autonomous match AI."""
import argparse
import json
from pathlib import Path
from playwright.sync_api import sync_playwright
from browser_quality import serve

ROOT = Path(__file__).resolve().parents[2]
PROBE = Path(__file__).with_name("team_lift_probe.js").read_text()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--browser", required=True)
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--baseline", action="store_true", help="Expect original destination rejection")
    args = parser.parse_args()
    rows = []
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with serve(args.root) as url, sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=args.browser)
        for hero, expected in ((3, "aegis"), (12, "vantage")):
            for assisted in (False, True):
                with browser.new_context(service_workers="block") as ctx:
                    page = ctx.new_page()
                    errors = []
                    page.on("pageerror", lambda e: errors.append(str(e)))
                    page.goto(url)
                    page.locator("#btEnter").click()
                    assert page.evaluate("HERO[29].id") == "relaya"
                    row = page.evaluate(PROBE, {"recipient": hero, "assisted": assisted,
                                                "expectedPlan": not args.baseline})
                    assert row["hero"] == expected and not errors, (row, errors)
                    rows.append(row)
                    args.out.write_text(json.dumps(rows, indent=2, allow_nan=False))
                    print({k: v for k, v in row.items() if k != "trajectory"}, flush=True)
        browser.close()


if __name__ == "__main__":
    main()
