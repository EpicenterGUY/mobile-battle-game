"""Bounded literal symbol navigation across current game source.

Not a parser or call graph: comments, strings, declarations and overrides
can be ambiguous. Inspect the complete definition and execution order.
"""
import argparse
import hashlib
import json
import re
import tempfile
from pathlib import Path

from dev import ROOT
from hero_index import source_files

IDENT = re.compile(r"[A-Za-z_$][A-Za-z0-9_$]*\Z")
BOUNDARY = r"[\w$]"


def locate(paths, names, root, limit):
    if len(set(names)) != len(names) or any(not IDENT.fullmatch(n) for n in names):
        raise ValueError("use unique literal identifiers")
    patterns = {}
    for name in names:
        key = re.escape(name)
        token = rf"(?<!{BOUNDARY}){key}(?!{BOUNDARY})"
        patterns[name] = (
            re.compile(token),
            re.compile(rf"(?:\b(?:function|class|const|let|var|def)\s+{token}|{token}\s*=(?!=))"),
            re.compile(rf"{token}\s*\("))
    results = {n: {"definition_or_assignment": [], "call_like": [], "other": []} for n in names}
    counts = {n: dict.fromkeys(results[n], 0) for n in names}
    files = {}
    for p in paths:
        raw = p.read_bytes()
        relative = p.relative_to(root).as_posix()
        found = False
        for lineno, line in enumerate(raw.decode("utf-8").splitlines(), 1):
            for name, (token, definition, call) in patterns.items():
                if not token.search(line):
                    continue
                found = True
                groups = []
                if definition.search(line):
                    groups.append("definition_or_assignment")
                if call.search(line):
                    groups.append("call_like")
                for group in groups or ["other"]:
                    counts[name][group] += 1
                    bucket = results[name][group]
                    if len(bucket) < limit:
                        bucket.append({"path":relative,"line":lineno})
        if found:
            files[relative] = hashlib.sha256(raw).hexdigest()
    return {"symbols":[{"name":name,"groups":{group:{"total":counts[name][group],
              "locations":rows,"not_shown":counts[name][group]-len(rows)}
              for group,rows in results[name].items()}} for name in names],
            "files_sha256":files,
            "limits":"Literal line matches, not actual call graph or final override resolution. Inspect complete functions and indirect calls."}


def self_test():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        a = root/"a.js"
        a.write_text("function test(a){return a;}\ntest(1);\ntestLong(2);\ntest = other;\n// test text\n",encoding="utf-8")
        b = root/"b.js"
        b.write_text("test(3);\n",encoding="utf-8")
        d = locate([a,b],["test"],root,1)["symbols"][0]["groups"]
        assert d["definition_or_assignment"]["total"]==2
        assert d["call_like"]["total"]==3 and d["call_like"]["not_shown"]==2
        assert d["other"]["total"]==1
        assert d["definition_or_assignment"]["locations"][0]["line"]==1
        assert locate([a],["unknown"],root,3)["symbols"][0]["groups"]["other"]["total"]==0
    print("PASS symbol navigation: exact identifiers, assignments, repeated definitions, explicit omissions")


if __name__ == "__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--symbol",action="append",default=[])
    p.add_argument("--limit",type=int,default=8)
    p.add_argument("--self-test",action="store_true")
    a=p.parse_args()
    if a.self_test:
        self_test()
    elif 1<=len(a.symbol)<=12 and 1<=a.limit<=40:
        print(json.dumps(locate(source_files(),a.symbol,ROOT,a.limit),ensure_ascii=False,separators=(",",":")))
    else:
        p.error("provide 1-12 identifiers and limit 1-40")
