import json,os,random,sys,hashlib
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"src"))
from mfa_gap.fetch import fetch_gem,RateLimited
from mfa_gap.core import classify
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
frame=json.load(open(ROOT+"/data/frame.json"))["frame"]
STRATA=[(1,100),(101,1000),(1001,5000),(5001,15000)]
def stratum(i): return [x for x in frame if STRATA[i][0]<=x["rank"]<=STRATA[i][1]]
def draw(seed,counts):
    rng=random.Random(seed); out=[]
    for i,c in enumerate(counts):
        pop=stratum(i)
        chosen=pop if c>=len(pop) else rng.sample(pop,c)
        for x in chosen: out.append({**x,"stratum":i+1})
    return out
def fetch_all(sample,cache_dir):
    os.makedirs(cache_dir,exist_ok=True)
    def one(item):
        path=os.path.join(cache_dir,item["name"].replace("/","_")+".json")
        if os.path.exists(path):
            rec=json.load(open(path))
            if not rec.get("_fetch_error"): return item,rec
        rec=fetch_gem(item["name"],with_owners=True)
        json.dump(rec,open(path,"w"))
        return item,rec
    with ThreadPoolExecutor(max_workers=4) as ex:
        return list(ex.map(one,sample))
if __name__=="__main__":
    mode=sys.argv[1]
    if mode=="pilot":
        sample=draw(20261225,[12,12,12,12])
        json.dump(sample,open(ROOT+"/data/pilot_sample.json","w"),indent=1)
        res=fetch_all(sample,ROOT+"/data/cache")
        from collections import Counter
        for i in range(1,5):
            rows=[classify(r["payload"]) if not r.get("_fetch_error") else {"category":"fetch_error","signal":"fetch_error"} for it,r in res if it["stratum"]==i]
            print("stratum",i,Counter(x["category"] for x in rows),Counter(x["signal"] for x in rows))
        rows=[classify(r["payload"]) if not r.get("_fetch_error") else {"category":"fetch_error","signal":"fetch_error"} for it,r in res]
        print("ALL",Counter(x["category"] for x in rows),Counter(x["signal"] for x in rows))
        json.dump([{"item":it,"category":classify(r["payload"])["category"] if not r.get("_fetch_error") else "fetch_error","signal":classify(r["payload"])["signal"] if not r.get("_fetch_error") else "fetch_error","downloads":(r["payload"] or {}).get("downloads")} for it,r in res],open(ROOT+"/data/pilot_results.json","w"),indent=1)
