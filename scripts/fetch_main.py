
import json,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"src"))
from sample_fetch import draw,fetch_all,ROOT
from mfa_gap.core import classify
from collections import Counter
sample=draw(20261224,[100,150,150,150])
json.dump(sample,open(ROOT+"/data/sample.json","w"),indent=1)
res=fetch_all(sample,ROOT+"/data/cache")
rows=[]
for it,r in res:
    c=classify(r["payload"]) if not r.get("_fetch_error") else {"category":"fetch_error","signal":"fetch_error"}
    rows.append({"item":it,"http_status":r["http_status"],"sha256":r["sha256"],"owner_count":r.get("owner_count"),"owners_sha256":r.get("owners_sha256"),"payload":r.get("payload"),**c})
with open(ROOT+"/data/snapshot.jsonl","w") as f:
    for row in rows: f.write(json.dumps(row)+"\n")
print(Counter(x["category"] for x in rows),Counter(x["signal"] for x in rows))
for i in range(1,5):
    s=[x for x in rows if x["item"]["stratum"]==i]
    print(i,Counter(x["category"] for x in s),Counter(x["signal"] for x in s))
