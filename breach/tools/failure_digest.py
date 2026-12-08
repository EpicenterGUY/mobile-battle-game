"""Bounded failure-log excerpts from an existing verification summary.

Preserves original logs, never reruns or approves tests. Error matches are
heuristic; absence of matches does not mean absence of a failure.
"""
import argparse
import hashlib
import json
import re
import tempfile
from pathlib import Path

from evidence_digest import digest

SIGNAL = re.compile(r"traceback|assertionerror|(?:^|\W)(?:error|exception|failed|fatal|timeout)(?:\W|$)|not ok", re.I)


def excerpt(path, max_lines=24, width=240):
    raw = path.read_bytes()
    lines = raw.decode("utf-8", errors="replace").splitlines()
    matches = [i for i, line in enumerate(lines) if SIGNAL.search(line)]
    # Always retain the last lines, including failures with no known signal.
    selected = set(range(max(0, len(lines)-min(6,max_lines)), len(lines)))
    for hit in reversed(matches):
        for i in (hit, hit-1, hit+1, hit-2, hit+2):
            if 0 <= i < len(lines) and len(selected) < max_lines:
                selected.add(i)
        if len(selected) >= max_lines:
            break
    rows = [{"line":i+1,"text":lines[i][:width],"truncated":len(lines[i])>width}
            for i in sorted(selected)]
    return {"bytes":len(raw),"sha256":hashlib.sha256(raw).hexdigest(),
            "lines":len(lines),"signal_lines":len(matches),
            "omitted_signal_lines":len(set(matches)-selected),
            "omitted_lines":len(lines)-len(rows),"excerpt":rows}


def failures(summary, max_lines=24, width=240):
    record = digest(summary)
    root = summary.resolve().parent
    result = []
    for item in record["failed_steps"]:
        name = item["log"]
        entry = dict(item)
        if isinstance(name,str) and Path(name).name == name and name not in ("",".",".."):
            candidate = root / name
            if candidate.is_file() and candidate.resolve().parent == root:
                entry["evidence"] = excerpt(candidate,max_lines,width)
        if "evidence" not in entry:
            entry["evidence_missing_or_unsafe"] = True
        result.append(entry)
    return {"status":record["status"],"head":record["head"],"dirty":record["dirty"],
            "profile":record["profile"],"failed_steps":result,
            "setup_error":record["setup_error"],"summary_sha256":record["summary_sha256"],
            "limits":"Heuristic excerpts only; inspect full original log and relevant source before fixing. No test or release approval."}


def self_test():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        log = root / "a.log"
        log.write_text("normal\n"*50+"Traceback\ncall\nAssertionError: "+"x"*400+"\nend\n", encoding="utf-8")
        summary = root / "summary.json"
        data = {"head":"fixture","dirty":False,"profile":"full","passed":False,
                "expected_steps":["a","b"],"steps":[{"name":"a","exit":1,"log":"a.log"}]}
        summary.write_text(json.dumps(data),encoding="utf-8")
        r = failures(summary,8,80)
        assert r["status"]=="FAILED"
        e = r["failed_steps"][0]["evidence"]
        assert len(e["excerpt"])<=8 and e["omitted_lines"]>0
        assert any(x["truncated"] and "AssertionError" in x["text"] for x in e["excerpt"])
        assert e["excerpt"][-1]["text"]=="end"
        log.write_text("unrecognized output\n"*30,encoding="utf-8")
        assert excerpt(log,8,80)["excerpt"][-1]["line"]==30
        data["steps"][0]["log"]="../outside.log"
        summary.write_text(json.dumps(data),encoding="utf-8")
        assert failures(summary)["failed_steps"][0]["evidence_missing_or_unsafe"]
        data["steps"]=[]; summary.write_text(json.dumps(data),encoding="utf-8")
        assert failures(summary)["status"].startswith("INCOMPLETE")
    print("PASS bounded failure excerpts: failure, tail fallback, truncation, unsafe path, incomplete summary")


if __name__ == "__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("summary",type=Path,nargs="?")
    p.add_argument("--lines",type=int,default=24)
    p.add_argument("--width",type=int,default=240)
    p.add_argument("--self-test",action="store_true")
    a=p.parse_args()
    if a.self_test:
        self_test()
    elif a.summary and 1<=a.lines<=80 and 40<=a.width<=1000:
        print(json.dumps(failures(a.summary,a.lines,a.width),ensure_ascii=False,separators=(",",":")))
    else:
        p.error("provide summary, 1-80 lines and 40-1000 width, or --self-test")
