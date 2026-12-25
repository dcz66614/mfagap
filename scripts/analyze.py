import json,os,math,random,hashlib
from collections import Counter
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows=[json.loads(l) for l in open(ROOT+"/data/snapshot.jsonl")]
frame=json.load(open(ROOT+"/data/frame.json"))
POP=[100,900,4000,10000]; N=sum(POP)
def wilson(k,n,z=1.959964):
    if n==0: return None
    p=k/n; d=1+z*z/n; c=(p+z*z/(2*n))/d; h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d
    return [max(0,c-h),min(1,c+h)]
def rate(k,n): return {"k":k,"n":n,"pct":round(100*k/n,2) if n else None,"wilson95":[round(100*x,2) for x in wilson(k,n)] if n else None}
ok=[r for r in rows if r["category"]!="fetch_error"]
cats=["signal_true","mandate_covered","truly_unresolved"]
def weighted(pred):
    est=0; var=0; per=[]
    for i in range(4):
        s=[r for r in ok if r["item"]["stratum"]==i+1]; n=len(s); k=sum(1 for r in s if pred(r)); p=k/n if n else 0
        W=POP[i]/N; est+=W*p
        # stratified FPC variance; census stratum (n==POP) -> 0
        if n>1 and n<POP[i]: var+=W*W*(1-n/POP[i])*p*(1-p)/(n-1)
        per.append({"stratum":i+1,"pop":POP[i],"n":n,"k":k,"pct":round(100*p,2),
                    "wilson95":None if i==0 else [round(100*x,2) for x in wilson(k,n)]})
    se=math.sqrt(var)
    return {"pct":round(100*est,2),"ci95_fpc":[round(100*max(0,est-1.959964*se),2),round(100*min(1,est+1.959964*se),2)],"per_stratum":per}
summary={"project":"P075 MfaGap","fetch_date":"2026-12-24","n_records":len(rows),"n_ok":len(ok),
 "fetch_errors":[{"name":r["item"]["name"],"http_status":r["http_status"]} for r in rows if r["category"]=="fetch_error"],
 "frame":{"source":"ecosyste.ms packages API rubygems sort=downloads desc per_page=100 pages1-150","n":15000,
   "sha256":hashlib.sha256(open(ROOT+"/data/frame.json","rb").read()).hexdigest(),
   "gems_over_180m_in_frame":sum(1 for x in frame["frame"] if x["downloads"]>180_000_000),
   "rank_15000_downloads":frame["frame"][-1]["downloads"]},
 "counts":dict(Counter(r["category"] for r in rows)),
 "signal_counts":dict(Counter(r["signal"] for r in rows)),
 "weighted":{c:weighted(lambda r,c=c:r["category"]==c) for c in cats},
 "weighted_raw_no_signal":weighted(lambda r:r["signal"]!="true"),
 "unweighted":{c:rate(sum(1 for r in ok if r["category"]==c),len(ok)) for c in cats},
 "unweighted_raw_no_signal":rate(sum(1 for r in ok if r["signal"]!="true"),len(ok))}
# composition of truly-unresolved
tu=[r for r in ok if r["category"]=="truly_unresolved"]
def band(d):
    for lim,label in [(10**6,"<=1M"),(10**7,"1-10M"),(5*10**7,"10-50M"),(180_000_000,"50-180M")]:
        if d<=lim: return label
    return ">180M"
summary["composition_truly_unresolved"]={
 "by_signal":dict(Counter(r["signal"] for r in tu)),
 "by_download_band":dict(Counter(band(r["downloads"]) for r in tu)),
 "by_latest_version_year":dict(sorted(Counter((r["version_created_at"] or "unknown")[:4] for r in tu).items())),
 "by_owner_count":dict(sorted(Counter(str(r["owner_count"]) for r in tu).items(),key=lambda x:(len(x[0]),x[0]))),
 "metadata_missing":sum(1 for r in tu if r.get("metadata_missing"))}
# reconciliation frame vs rubygems downloads
diffs=[abs(r["downloads"]-r["item"]["downloads"])/r["item"]["downloads"] for r in ok if r["item"]["downloads"]]
_maxr=max(ok,key=lambda r:abs(r["downloads"]-r["item"]["downloads"])/r["item"]["downloads"] if r["item"]["downloads"] else 0)
summary["reconciliation"]={"median_rel_diff_pct":round(100*sorted(diffs)[len(diffs)//2],4),
 "max_rel_diff_pct":round(100*max(diffs),3),
 "max_rel_diff_case":{"name":_maxr["item"]["name"],"rank":_maxr["item"]["rank"],"frame_downloads":_maxr["item"]["downloads"],"rubygems_downloads":_maxr["downloads"]},
 "mandate_class_disagreements_frame_vs_rubygems":sum(1 for r in ok if (r["item"]["downloads"]>180_000_000)!=(r["downloads"]>180_000_000))}
# audit selection
rng=random.Random(7502); audit_tu=rng.sample(tu,min(40,len(tu)))
false_other=[r for r in ok if r["signal"] in ("false","other_value")]
rng2=random.Random(7503); audit_fo=false_other if len(false_other)<=40 else rng2.sample(false_other,40)
json.dump({"truly_unresolved":[{"name":r["item"]["name"],"rank":r["item"]["rank"],"stratum":r["item"]["stratum"],"downloads":r["downloads"],"signal":r["signal"],"raw_value":r.get("raw_value"),"metadata":(r["payload"] or {}).get("metadata"),"version":r["version"],"version_created_at":r["version_created_at"],"owner_count":r["owner_count"]} for r in audit_tu],
 "false_other":[{"name":r["item"]["name"],"rank":r["item"]["rank"],"downloads":r["downloads"],"signal":r["signal"],"raw_value":r.get("raw_value"),"metadata":(r["payload"] or {}).get("metadata"),"category":r["category"]} for r in audit_fo]},
 open(ROOT+"/data/audit_cases.json","w"),indent=1)

# --- R1 revision additions: weighted composition, rank-319 split, single-source completeness ---
def _wcomp(keyfn):
    groups={}
    for r in tu: groups.setdefault(keyfn(r),[]).append(r)
    out={}
    # estimated TU total (domain denominator)
    X=sum(POP[i]*(sum(1 for r in ok if r["item"]["stratum"]==i+1 and r["category"]=="truly_unresolved")/sum(1 for r in ok if r["item"]["stratum"]==i+1)) for i in range(4))
    for g,rs in sorted(groups.items(),key=lambda kv:str(kv[0])):
        Y=sum(POP[i]*(sum(1 for r in rs if r["item"]["stratum"]==i+1)/sum(1 for r in ok if r["item"]["stratum"]==i+1)) for i in range(4))
        R=Y/X if X else 0
        var=0.0
        for i in range(4):
            s=[r for r in ok if r["item"]["stratum"]==i+1]; n=len(s)
            if n<=1 or n>=POP[i]: continue
            vals=[(1.0 if (r in rs) else 0.0)-R*(1.0 if r["category"]=="truly_unresolved" else 0.0) for r in s]
            m=sum(vals)/n; svar=sum((v-m)**2 for v in vals)/(n-1)
            var+=POP[i]**2*(1-n/POP[i])/n*svar
        se=(var**0.5)/X if X else 0
        out[str(g)]={"sample_k":len(rs),"sample_share_pct":round(100*len(rs)/len(tu),2),
          "estimated_frame_count":round(Y,1),"weighted_share_pct":round(100*R,2),
          "weighted_share_ci95":[round(100*max(0,R-1.959964*se),2),round(100*min(1,R+1.959964*se),2)]}
    return out
summary["weighted_composition_truly_unresolved"]={
 "estimated_frame_total":round(sum(POP[i]*(sum(1 for r in ok if r["item"]["stratum"]==i+1 and r["category"]=="truly_unresolved")/sum(1 for r in ok if r["item"]["stratum"]==i+1)) for i in range(4)),1),
 "by_download_band":_wcomp(lambda r:band(r["downloads"])),
 "by_latest_version_period":_wcomp(lambda r:"2025-2026" if (r["version_created_at"] or "")[:4] in ("2025","2026") else "pre-2025"),
 "by_owner_count_group":_wcomp(lambda r:"0" if r["owner_count"]==0 else "1" if r["owner_count"]==1 else ">=2")}
summary["owner_count_zero_all"]={"k":sum(1 for r in ok if r["owner_count"]==0),"n":len(ok),
 "by_category":dict(Counter(r["category"] for r in ok if r["owner_count"]==0)),
 "aws_prefixed":sum(1 for r in ok if r["owner_count"]==0 and r["item"]["name"].startswith("aws-")),
 "non_aws_names":[r["item"]["name"] for r in ok if r["owner_count"]==0 and not r["item"]["name"].startswith("aws-")]}
_pilot=json.load(open(ROOT+"/data/pilot_results.json"))
summary["pilot"]={"n":len(_pilot),"seed":20261225,"counts":dict(Counter(x["category"] for x in _pilot)),
 "signal_counts":dict(Counter(x["signal"] for x in _pilot)),
 "by_stratum":{str(s):dict(Counter(x["category"] for x in _pilot if x["item"]["stratum"]==s)) for s in range(1,5)}}
summary["census_mandate_examples"]=[r["item"]["name"] for r in ok if r["item"]["stratum"]==1 and r["category"]=="mandate_covered"][:8]
def _split(lo,hi):
    sub=[r for r in ok if lo<=r["item"]["rank"]<=hi]
    fr=[x for x in frame["frame"] if lo<=x["rank"]<=hi]
    return {"rank_range":[lo,hi],"frame_n":len(fr),"frame_over_180m":sum(1 for x in fr if x["downloads"]>180_000_000),
      "sample_n":len(sub),"sample_counts":dict(Counter(r["category"] for r in sub)),
      "sample_signal_true_pct":round(100*sum(1 for r in sub if r["signal"]=="true")/len(sub),2) if sub else None,
      "sample_truly_unresolved_pct":round(100*sum(1 for r in sub if r["category"]=="truly_unresolved")/len(sub),2) if sub else None}
summary["rank319_split"]={"mandate_line_rank":319,"rank_319_downloads":frame["frame"][318]["downloads"],
 "rank_320_downloads":frame["frame"][319]["downloads"],
 "stratum2_below_or_at_line":_split(101,319),"stratum2_above_line":_split(320,1000)}
summary["server_boolean_cast"]={"source":"rubygems/rubygems.org app/models/pusher.rb version_mfa_required? and app/models/version.rb rubygems_metadata_mfa_required? (GitHub code search, read 2026-12-24)",
 "rule":"ActiveRecord::Type::Boolean.new.cast(metadata['rubygems_mfa_required']): FALSE_VALUES and empty/nil cast false/nil, all other values cast true",
 "sample_other_or_false_values":0,"headline_impact":"none in this sample (0 false/other values); CLI classification aligned to server cast in R1 revision"}
ma_path=ROOT+"/data/manual_audit.json"
if os.path.exists(ma_path): summary["manual_audit"]=json.load(open(ma_path))
json.dump(summary,open(ROOT+"/results/summary.json","w"),indent=1)
print(json.dumps({k:summary[k] for k in ["counts","signal_counts","n_ok"]},indent=1))
for c in cats+["raw"]:
    w=summary["weighted"][c] if c!="raw" else summary["weighted_raw_no_signal"]
    print(c,w["pct"],w["ci95_fpc"],[(p["k"],p["n"],p["pct"]) for p in w["per_stratum"]])
print(summary["composition_truly_unresolved"]); print(summary["reconciliation"]); print("false_other",len(false_other))
