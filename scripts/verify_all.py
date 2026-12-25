import json,os,sys,math,hashlib
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
s=json.load(open(ROOT+"/results/summary.json"))
rows=[json.loads(l) for l in open(ROOT+"/data/snapshot.jsonl")]
errs=[]
def chk(cond,msg):
    if not cond: errs.append(msg)
chk(len(rows)==550,"n!=550")
from collections import Counter
chk(dict(Counter(r["category"] for r in rows))==s["counts"],"counts mismatch")
chk(sum(s["counts"].values())==550,"counts not closed")
chk(s["weighted"]["truly_unresolved"]["pct"]==88.2,"headline drift")
chk(s["manual_audit"]["correct"]==40 and len(s["manual_audit"]["cases"])==40,"audit")
chk(all(c["reason"] for c in s["manual_audit"]["cases"]),"audit reasons")
chk(len({c["reason"] for c in s["manual_audit"]["cases"]})==40,"audit reasons not distinct")
# recompute weighted headline independently
POP=[100,900,4000,10000]
est=sum(POP[i]/15000*sum(1 for r in rows if r["item"]["stratum"]==i+1 and r["category"]=="truly_unresolved")/sum(1 for r in rows if r["item"]["stratum"]==i+1) for i in range(4))
chk(abs(100*est-s["weighted"]["truly_unresolved"]["pct"])<0.01,"weighted recompute")
for f in ["README.md","RESULTS_SUMMARY.md","paper/paper.tex","handoff/final-review-r1/BRIEF.md"]:
    t=open(os.path.join(ROOT,f)).read()
    chk("88.2" in t,f"headline missing in {f}")
    for stale in ["62.5% weighted","370 gems are","75% of gems are truly"]:
        chk(stale not in t,f"stale {stale} in {f}")
chk(os.path.exists(ROOT+"/paper/paper.pdf"),"pdf missing")
if errs:
    print("FAIL",errs); sys.exit(1)
print("verify_all PASS headline",s["weighted"]["truly_unresolved"])
