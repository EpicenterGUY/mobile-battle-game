"""Join motion and FX evidence into a roster review queue, never a quality grade."""
import argparse
import json
from collections import Counter
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
ACTIONS={"motion":("basic","shift","e","q"),"fx":("shift","e","q")}
FRAMES={"motion":(-1,0,4,10,18,30,48,72,100,144),"fx":(-1,0,12,29,48,72,120,180,240)}
STATUS={"observed-not-approved","linked-grip-review","no-observed-arm","invalid-arm-coordinate","invalid-linked-grip"}
PENDING=("외형·실루엣","골격·관절","무기 파지","대기·이동","공격·장전·시전",
         "스킬 구성·재미","전투 정체성","이펙트·가독성","궁극기","실제 판정",
         "타격감·음향","특수 기믹","조작·AI","실전 밸런스","기술 안정성")


def validate(report,kind,roster,folder=None):
    heroes=report["heroes"]
    if not heroes or len(heroes)!=len(set(heroes)) or not set(heroes)<=set(roster):
        raise ValueError("invalid hero selection")
    builds=report["builds"]
    if len(builds)!=1 or not isinstance(builds[0],str) or not builds[0]:
        raise ValueError("ambiguous build")
    expected={(h,a,s) for h in heroes for a in ACTIONS[kind] for s in (-1,1)}
    result={}
    for c in report["rows"]:
        k=(c["id"],c["action"],c["side"])
        if k not in expected or k in result or c["build"]!=builds[0]:
            raise ValueError(f"unexpected, duplicate or mixed build case {k}")
        if type(c["accepted"]) is not bool:
            raise ValueError(f"invalid acceptance {k}")
        wanted=FRAMES[kind] if c["accepted"] else (-1,)
        if tuple(r["frame"] for r in c["rows"])!=wanted:
            raise ValueError(f"invalid frame coverage {k}")
        name=c["sheet"]
        if not isinstance(name,str) or name!=Path(name).name or not name.endswith(".png"):
            raise ValueError(f"unsafe evidence path {k}")
        if folder is not None and not (folder/name).is_file():
            raise ValueError(f"missing sheet {k}")
        if kind=="motion" and any(r["status"] not in STATUS for r in c["rows"]):
            raise ValueError(f"unknown motion status {k}")
        if kind=="fx" and not isinstance(c["cues"],list):
            raise ValueError(f"invalid cue evidence {k}")
        result[k]=c
    if result.keys()!=expected:
        raise ValueError(f"missing cases {sorted(expected-result.keys())}")
    for k,n in (("cases",len(result)),("accepted",sum(c["accepted"] for c in result.values())),
                ("frames",sum(len(c["rows"]) for c in result.values()))):
        if report[k]!=n:
            raise ValueError(f"inconsistent {k}")
    return builds[0],result


def join(motion,fx,roster,folders=(None,None),provenance=None):
    mb,m=validate(motion,"motion",roster,folders[0])
    fb,f=validate(fx,"fx",roster,folders[1])
    if mb!=fb:
        raise ValueError("different game builds")
    # Build labels alone are not source identity. The CI caller must validate
    # the runtime tree and pass its provenance; local reports remain unverified.
    output=[]
    for slot,h in enumerate(roster,1):
        cases=[];flags=[]
        for kind,source in (("motion",m),("fx",f)):
            for action in ACTIONS[kind]:
                for side in (-1,1):
                    key=(h,action,side)
                    c=source.get(key)
                    if c is None:continue
                    issues=[]
                    if not c["accepted"]:issues.append("cast-rejected: fixture or gameplay requires review")
                    if kind=="motion":
                        issues.extend(sorted({r["status"] for r in c["rows"] if r["status"]!="observed-not-approved"}))
                    if kind=="fx" and c["accepted"] and not c["cues"]:
                        issues.append("no-observed-cue: not proof of missing FX")
                    ref={"kind":kind,"action":action,"side":side,"sheet":c["sheet"],
                         "accepted":c["accepted"],"fixture":c.get("fixture","unspecified"),
                         "frames":len(c["rows"]),"flags":issues}
                    cases.append(ref)
                    flags.extend({"kind":kind,"action":action,"side":side,"reason":i} for i in issues)
        coverage=Counter(c["kind"] for c in cases)
        important=[x for x in flags if not x["reason"].startswith("no-observed-cue")]
        priority="investigate" if important else "late-visual-review" if slot>=51 else "visual-review"
        if not cases:priority="evidence-missing"
        output.append({"slot":slot,"hero":h,"priority":priority,"coverage":dict(coverage),
                       "cases":cases,"flags":flags,"quality_grade":"미검증","approval":"대기",
                       "pending_human_review":list(PENDING)})
    order={"investigate":0,"late-visual-review":1,"visual-review":2,"evidence-missing":3}
    output.sort(key=lambda x:(order[x["priority"]],x["slot"]))
    return {"build":mb,"provenance":provenance or {"status":"unverified-local-input"},
            "summary":{"roster":len(roster),"motion_heroes":len(motion["heroes"]),
                       "fx_heroes":len(fx["heroes"]),"both":len(set(motion["heroes"])&set(fx["heroes"])),
                       "priority":dict(Counter(x["priority"] for x in output)),"approved":0},
            "heroes":output,"limits":"Queue prioritizes fixture/technical flags and user-requested late roster. No relative hero benchmark, automatic grade or approval. Cue counts do not measure visual quality. Human review, real device, audio and PvP remain necessary."}


def markdown(result):
    lines=["# Breach quality evidence queue", "",f'Build: {result["build"]}',
           f'Provenance: {result["provenance"]["status"]}',"",result["limits"],"",
           "|Slot|Hero|Motion cases / 8|FX cases / 6|Priority|Flags|Approval|",
           "|---:|---|---:|---:|---|---:|---|"]
    for h in result["heroes"]:
        lines.append(f'|{h["slot"]}|{h["hero"]}|{h["coverage"].get("motion",0)}|{h["coverage"].get("fx",0)}|{h["priority"]}|{len(h["flags"])}|{h["approval"]}|')
    lines.extend(["","## Investigation details",""])
    for h in result["heroes"]:
        if h["priority"]!="investigate":continue
        lines.append(f'### {h["hero"]}')
        lines.extend(f'- {f["kind"]} {f["action"]} {f["side"]:+d}: {f["reason"]}' for f in h["flags"])
    return "\n".join(lines)+"\n"


def self_test():
    roster=[f"h{i}" for i in range(1,71)]
    def sample(kind,h):
        rows=[]
        for a in ACTIONS[kind]:
            for s in (-1,1):
                rows.append({"id":h,"action":a,"side":s,"build":"B302","accepted":True,
                             "rows":[{"frame":n,"status":"observed-not-approved"} for n in FRAMES[kind]],
                             "sheet":f"{h}-{a}-{s}.png","cues":[]})
        return {"builds":["B302"],"heroes":[h],"rows":rows,"cases":len(rows),
                "accepted":len(rows),"frames":sum(len(c["rows"]) for c in rows)}
    m=sample("motion","h51");f=sample("fx","h51")
    out=join(m,f,roster)
    assert out["summary"]["both"]==1 and out["summary"]["approved"]==0
    assert out["heroes"][0]["priority"]=="late-visual-review"
    m["rows"][0]["rows"][0]["status"]="linked-grip-review"
    assert join(m,f,roster)["heroes"][0]["priority"]=="investigate"
    for bad in ({**m,"cases":0},{**m,"rows":m["rows"][:-1]},
                {**m,"rows":m["rows"]+[m["rows"][0]]},{**m,"builds":["B301"]}):
        try:join(bad,f,roster)
        except ValueError:pass
        else:raise AssertionError("invalid evidence accepted")
    print("quality queue self-test passed: coverage, build, duplicate, counts, priority, no approval")


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--motion",type=Path);p.add_argument("--fx",type=Path)
    p.add_argument("--out",type=Path);p.add_argument("--provenance",type=Path)
    p.add_argument("--self-test",action="store_true")
    a=p.parse_args()
    if a.self_test:self_test()
    if not any((a.motion,a.fx,a.out,a.provenance)):
        if a.self_test:return
        p.error("provide reports or --self-test")
    if not all((a.motion,a.fx,a.out)):p.error("motion, fx and out required")
    def read(path):return json.loads(path.read_text(encoding="utf-8"))
    roster=[h for _,h in read(ROOT/"standards/roster-order.json")["order"]]
    if len(roster)!=70 or len(set(roster))!=70:raise ValueError("invalid roster")
    result=join(read(a.motion),read(a.fx),roster,(a.motion.parent,a.fx.parent),
                read(a.provenance) if a.provenance else None)
    a.out.mkdir(parents=True,exist_ok=True)
    (a.out/"queue.json").write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    (a.out/"queue.md").write_text(markdown(result),encoding="utf-8")
    print(json.dumps(result["summary"],ensure_ascii=False))


if __name__=="__main__":main()
