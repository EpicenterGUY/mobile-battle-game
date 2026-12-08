"""Generate a local hero source map from the locked roster and actual browser names.

The source map is a bounded heuristic, not a complete dependency or dispatch graph.
No game files are modified. Regenerate after source changes.
"""
import argparse
import hashlib
import json
import re
import sys
import subprocess
from pathlib import Path
from dev import ROOT, BREACH, excerpt

LOCK = BREACH / "standards/roster-order.json"
GROUPS = ("registration", "combat", "motion", "fx", "ai", "tests", "other")
LIMIT = 12


def roster_lock():
    order = json.loads(LOCK.read_text(encoding="utf-8"))["order"]
    if [n for n, _ in order] != list(range(len(order))) or len({h for _, h in order}) != len(order):
        raise ValueError("invalid roster lock")
    return order


def source_files():
    raw = subprocess.check_output(["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard", "--", "breach"], cwd=ROOT)
    paths = {ROOT / p.decode("utf-8") for p in raw.split(b"\0") if p}
    return sorted(p for p in paths if p.is_file() and p.suffix in (".js", ".html", ".py", ".cjs", ".mjs", ".ts", ".tsx", ".mts", ".cts")
                  and p.relative_to(BREACH).parts[0] not in ("tools", "standards"))


def digest(paths):
    h = hashlib.sha256()
    for p in [LOCK, *paths]:
        h.update(p.relative_to(ROOT).as_posix().encode("utf-8"))
        h.update(b"\0")
        h.update(hashlib.sha256(p.read_bytes()).digest())
    return h.hexdigest()


def runtime_roster():
    sys.path.insert(0, str(BREACH / "tests"))
    from browser_quality import serve
    from playwright.sync_api import sync_playwright
    with serve(ROOT) as url, sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path="/usr/bin/chromium")
        try:
            page = browser.new_page(service_workers="block")
            page.goto(url, wait_until="load")
            page.locator("#btEnter").click()
            return page.evaluate("HERO.map((h,index)=>({index,id:h.id,name:h.name,ko:h.ko,role:h.role}))")
        finally:
            browser.close()


def category(path, symbol, line):
    if path.startswith("breach/tests/"):
        return "tests"
    if re.search(r"\b(?:HERO|[A-Z0-9_]+DATA)\s*(?:=|\.push)", line) or re.search(r"""["']?id["']?\s*:\s*["']""", line):
        return "registration"
    key = (path + " " + symbol).lower()
    if re.search(r"bot|nav|supporttarget", key):
        return "ai"
    if re.search(r"pose|rig|motion|gait|weapon|hand|leg|grip", key):
        return "motion"
    if re.search(r"fx|art|draw|cue|visual|effect", key):
        return "fx"
    if re.search(r"skill|basic|cast|hit|damage|contact|attack|ult|field|tick|jump|pulse", key):
        return "combat"
    return "other"


def patterns(hero):
    i, hid = hero["index"], hero["id"]
    # exact string ID, named symbols (e.g. b297RelayMoveTarget not always
    # detectable), explicit numeric hero tests and indexed known hero tables.
    named = re.compile(re.escape(hid), re.I)
    exact = re.compile(r"""['"]""" + re.escape(hid) + r"""['"]""", re.I)
    slot = re.compile(r"\b(?:\w+\.)?hero\s*={2,3}\s*" + str(i) + r"(?!\d)|"
                      r"\b(?:HERO|MOTION_BY_HERO|MOTION_HANDS|RIGS|BOT_STYLE|SKILL_INFO|AUX_SKILLS|PASSIVES|FX_CAST|FX_FAMILY|MUTATIONS|ALT_MUTATIONS|ASCEND|IDENTITIES|TOUCH_REACH)\[" + str(i) + r"\]")
    return exact, named, slot


def scan(heroes, paths):
    results = {h["id"]: {g: [] for g in GROUPS} for h in heroes}
    counts = {h["id"]: {g: 0 for g in GROUPS} for h in heroes}
    regexes = [(h["id"], *patterns(h)) for h in heroes]
    for p in paths:
        rel = p.relative_to(ROOT).as_posix()
        current = ""
        for n, line in enumerate(p.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            decl = re.match(r"\s*(?:async\s+)?(?:function|def)\s+([\w$]+)\s*\(", line)
            if decl:
                current = decl.group(1)
            elif re.match(r"^(?:const|let|class)\s+", line):
                current = ""
            for hid, exact, named, slot in regexes:
                m = exact.search(line)
                kind, rank = "literal ID", 0
                if not m:
                    m = slot.search(line)
                    kind, rank = "explicit slot", 1
                if not m:
                    # Named-function declaration or file-name hints only; avoid arbitrary prose fragments.
                    if decl and named.search(decl.group(1)):
                        m = named.search(line, decl.start(1))
                    elif n == 1 and named.search(p.stem):
                        m = named.search(line)
                    kind, rank = "name fragment (heuristic)", 2
                if not m:
                    continue
                group = category(rel, current, line)
                counts[hid][group] += 1
                hits = results[hid][group]
                row = {"path": rel, "line": n, "symbol_hint": current,
                       "match": kind, "excerpt": excerpt(line, m.start(), 140), "rank": rank}
                hits.append(row)
                hits.sort(key=lambda x:(x["rank"],x["path"],x["line"]))
                if len(hits) > LIMIT:
                    hits.pop()
    return results, counts


def build(out):
    paths = source_files()
    before = digest(paths)
    heroes = runtime_roster()
    if [[h["index"],h["id"]] for h in heroes] != roster_lock():
        raise ValueError("runtime roster differs from locked order")
    if any(not h["ko"] or not h["name"] for h in heroes):
        raise ValueError("missing runtime hero name")
    results, counts = scan(heroes, paths)
    if before != digest(source_files()):
        raise ValueError("source changed during index generation")
    if any(not sum(counts[h["id"]].values()) for h in heroes):
        raise ValueError("hero has no source matches")
    data = {"source_digest": before, "heroes": [
        {**h, "hits": results[h["id"]], "counts": counts[h["id"]]} for h in heroes]}
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(data, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    print(f"Indexed {len(heroes)} runtime heroes, {len(paths)} source files.")
    print("All IDs match roster lock. Source references are heuristic.")
    print(out)


def load_current(index):
    data = json.loads(index.read_text(encoding="utf-8"))
    if data["source_digest"] != digest(source_files()):
        raise ValueError("stale index: regenerate with build")
    if [[h["index"], h["id"]] for h in data["heroes"]] != roster_lock():
        raise ValueError("index roster mismatch")
    return data


def resolve_hero(data, name):
    q = name.strip().casefold()
    matches = [h for h in data["heroes"] if q in {h["id"].casefold(),h["name"].casefold(),h["ko"].casefold(),str(h["index"])}]
    if len(matches) != 1:
        raise ValueError("hero not found or ambiguous: use exact ID, displayed name or slot")
    return matches[0]


def lookup(index, name, group=None):
    h = resolve_hero(load_current(index), name)
    print(f'{h["index"]} {h["id"]} / {h["ko"]} / {h["name"]} | {h["role"]}')
    for g in ([group] if group else GROUPS):
        rows = h["hits"][g]
        print(f'{g}: {h["counts"][g]} matching lines')
        for r in rows[:LIMIT if group else 3]:
            print(f'  {r["path"]}:{r["line"]} {r["match"]} | {r["symbol_hint"]} | {r["excerpt"]}')
    print("Hints only: inspect actual functions, callers, shared/late overrides and tests before editing.")


def self_test():
    h = {"index": 29, "id":"relaya"}
    exact, named, slot = patterns(h)
    assert exact.search("'relaya'") and not exact.search("'relayax'")
    assert slot.search("a.hero===29") and not slot.search("a.hero===290")
    assert slot.search("MOTION_BY_HERO[29]") and not slot.search("items[29]")
    assert named.search("b251RelayaHit")
    assert category("breach/tests/test.py", "bot", "") == "tests"
    assert category("breach/index.html", "b168LiftBot", "") == "ai"
    assert category("breach/index.html", "weaponPose", "") == "motion"
    print("PASS hero index unit tests")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="action", required=True)
    sub.add_parser("self-test")
    b = sub.add_parser("build")
    b.add_argument("--out", type=Path, required=True)
    l = sub.add_parser("hero")
    l.add_argument("name")
    l.add_argument("--index", type=Path, required=True)
    l.add_argument("--group", choices=GROUPS)
    a = p.parse_args()
    if a.action == "build":
        build(a.out)
    elif a.action == "hero":
        lookup(a.index,a.name,a.group)
    else:
        self_test()


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as e:
        print(f"ERROR: {e}", file=sys.stderr)
        sys.exit(2)
