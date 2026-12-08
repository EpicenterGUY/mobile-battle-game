"""Native fixed-step 3v3 AI baseline; not a PvP balance approval.
Run: python breach/tests/browser_team_audit.py --out /tmp/team-audit.json
"""
import argparse
import json
from pathlib import Path
from playwright.sync_api import sync_playwright
from browser_quality import serve

ROOT = Path(__file__).resolve().parents[2]
PROBE = Path(__file__).with_name("team_audit_probe.js").read_text()
# Locked HERO indices from B297. Duplicates across teams are allowed by native start().
CASES = {
    "balanced_vs_ranged": ((3, 12, 2), (0, 4, 19)),
    "mobility_vs_healing": ((3, 12, 29), (3, 12, 2)),
    "double_tank": ((3, 33, 2), (3, 12, 2)),
    "double_support": ((2, 29, 12), (3, 12, 2)),
    "triple_control": ((14, 31, 32), (3, 12, 2)),
    "melee_dive": ((1, 16, 18), (3, 12, 2)),
    "updraft_vs_healing": ((3, 12, 31), (3, 12, 2)),
    "limen_vs_healing": ((3, 12, 57), (3, 12, 2)),
    "baryon_vs_aegis": ((65, 12, 2), (3, 12, 2)),
}
EXPECTED = {3: "aegis", 12: "vantage", 2: "seraph", 0: "rupture",
            4: "volt", 19: "vector", 33: "rampart", 29: "relaya",
            14: "orbit", 31: "updraft", 32: "lattice", 1: "tempest",
            16: "talon", 18: "reaper", 57: "limen", 65: "baryon"}
# Index 29 is resolved and printed from the actual roster, with the Korean
# name checked to avoid silently testing the wrong support hero.


def run(browser, url, name, teams, seed, seconds, scenario):
    with browser.new_context(viewport={"width": 1280, "height": 800},
                             service_workers="block") as context:
        page = context.new_page()
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.goto(url, wait_until="load", timeout=60000)
        page.locator("#btEnter").click(timeout=15000)
        roster = page.evaluate("HERO.map(h=>({id:h.id,ko:h.ko}))")
        assert len(roster) == len({h["id"] for h in roster}) == 70
        assert all(roster[i]["id"] == h for i, h in EXPECTED.items()), roster
        assert roster[29]["ko"] == "릴레이아", roster[29]
        result = page.evaluate(PROBE, {"teams": teams, "seed": seed,
                                        "seconds": seconds, "scenario": scenario})
        # Reject NaN/Infinity serialized by Playwright as null for numeric metrics.
        final = result["final"]
        for player in final["players"]:
            assert all(isinstance(player[k], (int, float)) for k in
                       ("hp", "x", "y", "pvpDamage", "pveDamage", "level", "botTicks"))
            assert player["auxSpeedSamples"] <= player["aliveSamples"]
            assert player["enemyNearSamples"] <= player["aliveSamples"]
        assert final["elapsed"] > 0 and len(final["players"]) == 6
        if scenario == "contact":
            assert sum(p["pvpDamage"] for p in final["players"]) > 0, "no actual contact"
        assert not errors, errors
        result["case"] = name
        print(scenario, name, seed, final["elapsed"], final["score"], final["progress"],
              [(p["hero"], round(p["pvpDamage"]), round(p["pveDamage"]),
                round(p["contrib"]["healing"]), round(p["contrib"]["blocked"]),
                p["directAllySpeed"], p["directSelfSpeed"], p["unknownSpeed"], p["enemyNearSamples"],
                p["allyJumpsProvided"], p["allyJumpsReceived"], p["pulseAllySpeed"])
               for p in final["players"]], "rngCalls", result["rngCalls"], flush=True)
        print("lift funnel", [(p["hero"], p["relayCreated"], p["relayTargeted"],
                              p["liftAvailableSamples"], p["liftPlanCalls"], p["liftPlans"],
                              p["allyNearSamples"], p["jumpSources"], p["accepted"])
                             for p in final["players"]], flush=True)
        return result


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--browser", default="/usr/bin/chromium")
    cli.add_argument("--out", type=Path, required=True)
    cli.add_argument("--root", type=Path, default=ROOT, help="serve an independent baseline checkout using the same audit probe")
    cli.add_argument("--seconds", type=int, default=90)
    cli.add_argument("--scenario", choices=("native", "contact"), default="native")
    cli.add_argument("--seed", type=int, action="append")
    cli.add_argument("--case", choices=CASES, action="append")
    cli.add_argument("--rotate", action="store_true", help="compare an additional cyclic deployment-slot rotation")
    cli.add_argument("--repeat", action="store_true", help="repeat first fixture for determinism check")
    args = cli.parse_args()
    if not 10 <= args.seconds <= 1500:
        cli.error("audit supports 10–1500 simulated seconds")
    rows = []
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with serve(args.root.resolve()) as url, sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=args.browser)
        for name in args.case or CASES:
            for seed in args.seed or [297]:
                teams = CASES[name]
                for rotation in range(2 if args.rotate else 1):
                    arranged = tuple(t[rotation:]+t[:rotation] for t in teams)
                    for swap in (False, True):
                        ordered = arranged[::-1] if swap else arranged
                        row = run(browser, url, name, ordered, seed, args.seconds, args.scenario)
                        row["swapped"] = swap
                        row["rotation"] = rotation
                        rows.append(row)
                        args.out.write_text(json.dumps(rows, ensure_ascii=False, indent=2,
                                                       allow_nan=False))
        if args.repeat:
            first = rows[0]
            again = run(browser, url, first["case"], first["teams"],
                        first["seed"], first["seconds"], first["scenario"])
            # Native engine may have residual nondeterminism; report it, never hide it.
            same = first["final"] == again["final"] and first["checkpoints"] == again["checkpoints"]
            again["repeatMatches"] = same
            rows.append(again)
            args.out.write_text(json.dumps(rows, ensure_ascii=False, indent=2, allow_nan=False))
            print("identical seeded repeat:", same, flush=True)
            assert same, "fixed-step repeat diverged; investigate before interpreting"
        browser.close()


if __name__ == "__main__":
    main()
