"""Create and validate unregistered Breach hero design/rework drafts.

Schema validation never registers a hero, implements a handler, or approves quality.
Incomplete inputs remain null, not invented gameplay values.
"""
import argparse
import copy
import json
import re
import sys
from pathlib import Path

from dev import ROOT, BREACH
from hero_index import load_current, resolve_hero, roster_lock

STANDARDS = BREACH / "standards"
TEMPLATE = STANDARDS / "hero.template.json"
SCHEMA = STANDARDS / "hero.schema.json"
ACTION_SLOTS = (("basic", "basic"), ("passive", "passive"),
                ("s1", "skill"), ("s2", "skill"), ("ult", "ultimate"),
                ("aux", "auxiliary"))


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def blank(value):
    if isinstance(value, dict):
        return {k: blank(v) for k, v in value.items()}
    if isinstance(value, list):
        return []
    return None


def make_draft(identity, template):
    draft = blank(template)
    draft["schemaVersion"] = template["schemaVersion"]
    draft["identity"] = {**draft["identity"], **identity, "difficulty": "unverified"}
    sample = template["combat"]["actions"][0]
    draft["combat"]["actions"] = [
        {**blank(sample), "id": slot, "phase": phase}
        for slot, phase in ACTION_SLOTS
    ]
    draft["evidence"]["status"] = "draft"
    draft["evidence"]["cases"] = [
        {"kind": k, "result": "unverified", "source": None, "scope": None}
        for k in ("data", "function", "render", "device", "balance", "audio")
    ]
    return draft


def save_new(path, data):
    path = path.resolve()
    if path.is_relative_to(ROOT.resolve()):
        raise ValueError("generate draft outside repository; review before adding to a design-only directory")
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2, allow_nan=False)
        f.write("\n")


def compatibility(data, order):
    identity = data.get("identity")
    if not isinstance(identity, dict):
        return ["identity absent"]
    by_id = {hid: slot for slot, hid in order}
    hid, slot = identity.get("id"), identity.get("legacyIndex")
    if not isinstance(hid, str) or not re.fullmatch(r"[a-z][a-z0-9-]*", hid):
        return ["invalid hero ID"]
    if hid in by_id:
        if type(slot) is not int or slot != by_id[hid]:
            return [f"existing hero {hid} must keep slot {by_id[hid]}"]
    elif slot is not None:
        return ["new draft must keep legacyIndex=null; registration is separately authorized"]
    return []


def semantic_errors(data):
    combat = data["combat"]
    ids = [a["id"] for a in combat["actions"]]
    errors = []
    if len(ids) != len(set(ids)):
        errors.append("combat.actions: duplicate action ID")
    for group in ("variants", "transcend"):
        for row in combat[group]:
            if row["action"] not in ids:
                errors.append(f"combat.{group}: unknown action {row['action']}")
    for group, entries in (("motion.states", data["motion"]["states"]),
                           ("combat.variants", [v["id"] for v in combat["variants"]])):
        if len(entries) != len(set(entries)):
            errors.append(f"{group}: duplicate entry")
    return errors


def inspect(data, schema, order):
    from jsonschema import Draft202012Validator
    Draft202012Validator.check_schema(schema)
    errors = sorted(Draft202012Validator(schema).iter_errors(data),
                    key=lambda e: tuple(str(p) for p in e.absolute_path))
    structural = [f'{"/".join(map(str, e.absolute_path)) or "/"}: {e.message}' for e in errors]
    if not isinstance(data, dict):
        return structural
    result = structural + compatibility(data, order)
    if not structural:
        result += semantic_errors(data)
    if isinstance(data.get("evidence"), dict) and data["evidence"].get("status") == "approved":
        result.append("approved state is outside draft tool; use human quality approval procedure")
    return result


def review(path, limit):
    data = read(path)
    errors = inspect(data, read(SCHEMA), roster_lock())
    print("Draft structure:", "INCOMPLETE / INVALID" if errors else "VALID (design only)")
    print("Issues:", len(errors))
    for issue in errors[:limit]:
        print("-", issue[:240])
    if len(errors) > limit:
        print(f"… {len(errors)-limit} more; increase --limit or inspect the draft.")
    print("No implementation, registration, actual balance or quality approval implied.")
    return 1 if errors else 0


def self_test():
    template, schema, order = read(TEMPLATE), read(SCHEMA), roster_lock()
    assert not inspect(template, schema, order)
    draft = make_draft({"id":"relaya","legacyIndex":29,"name":"RELAYA",
                        "localizedName":"릴레이아","role":"기동 지원"}, template)
    assert draft["stats"]["health"] is None
    assert [a["id"] for a in draft["combat"]["actions"]] == [s for s,_ in ACTION_SLOTS]
    assert draft["evidence"]["status"] == "draft"
    assert inspect(draft, schema, order)
    assert not compatibility(draft, order)
    wrong = copy.deepcopy(draft)
    wrong["identity"]["legacyIndex"] = 30
    assert compatibility(wrong, order)
    wrong = copy.deepcopy(template)
    wrong["identity"]["legacyIndex"] = 70
    assert inspect(wrong, schema, order)
    wrong = copy.deepcopy(template)
    wrong["combat"]["transcend"][0]["action"] = "absent"
    assert inspect(wrong, schema, order)
    wrong = copy.deepcopy(template)
    wrong["evidence"]["status"] = "approved"
    assert inspect(wrong, schema, order)
    print("PASS draft schema, incomplete, compatibility, reference and approval cases")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="action", required=True)
    sub.add_parser("self-test")
    init = sub.add_parser("init")
    choice = init.add_mutually_exclusive_group(required=True)
    choice.add_argument("--hero", help="existing runtime hero name, ID or slot")
    choice.add_argument("--id", help="new design-only ID")
    init.add_argument("--index", type=Path)
    init.add_argument("--name")
    init.add_argument("--ko")
    init.add_argument("--role")
    init.add_argument("--out", type=Path, required=True)
    check = sub.add_parser("review")
    check.add_argument("draft", type=Path)
    check.add_argument("--limit", type=int, default=15, choices=range(1,201), metavar="1-200")
    a = p.parse_args()
    if a.action == "self-test":
        self_test()
    elif a.action == "review":
        return review(a.draft,a.limit)
    else:
        if a.hero:
            if not a.index:
                p.error("--hero requires --index")
            h = resolve_hero(load_current(a.index), a.hero)
            identity = {"id":h["id"],"legacyIndex":h["index"],"name":h["name"],
                        "localizedName":h["ko"],"role":h["role"]}
        else:
            identity = {"id":a.id,"legacyIndex":None,"name":a.name,
                        "localizedName":a.ko,"role":a.role}
            if a.id in dict((hid,slot) for slot,hid in roster_lock()):
                p.error("existing hero: use --hero with fresh index")
        draft = make_draft(identity, read(TEMPLATE))
        errors = compatibility(draft, roster_lock())
        if errors:
            raise ValueError("; ".join(errors))
        save_new(a.out,draft)
        print("Created incomplete design-only draft:",a.out)
        print("Fill actual values and evidence; review before any runtime changes.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError) as e:
        print(f"ERROR: {e}",file=sys.stderr)
        sys.exit(2)
