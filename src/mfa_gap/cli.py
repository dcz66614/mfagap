import argparse,sys,json
from .core import classify
from .fetch import fetch_gem,RateLimited
def main(argv=None):
    p=argparse.ArgumentParser(prog="mfa-gap",description="Check the public MFA-requirement signal of RubyGems gems. Exit 1 iff any gem is truly-unresolved (no signal and <=180M cumulative downloads). Absence of signal does NOT mean an account lacks MFA.")
    p.add_argument("gems",nargs="+",help="gem names")
    p.add_argument("--json",action="store_true")
    p.add_argument("--no-owners",action="store_true")
    a=p.parse_args(argv); rows=[]; worst=0
    for name in a.gems:
        try: rec=fetch_gem(name,with_owners=not a.no_owners)
        except RateLimited:
            print(f"{name}: RATE LIMITED (429) - stopping",file=sys.stderr); return 2
        except Exception as e:
            print(f"{name}: fetch error {e}",file=sys.stderr); worst=max(worst,2); continue
        if rec.get("_fetch_error"):
            rows.append({"name":name,"category":"fetch_error","http_status":rec["http_status"]}); worst=max(worst,2); continue
        c=classify(rec["payload"]); c["name"]=name; c["owner_count"]=rec.get("owner_count"); rows.append(c)
        if c["category"]=="truly_unresolved": worst=max(worst,1)
        elif c["category"]=="fetch_error": worst=max(worst,2)
    if a.json: print(json.dumps(rows,indent=1))
    else:
        for r in rows: print(f"{r['name']}: {r['category']} (signal={r.get('signal')}, downloads={r.get('downloads')}, owners={r.get('owner_count')})")
    return worst
if __name__=="__main__": sys.exit(main())
