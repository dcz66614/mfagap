import json,hashlib,time,urllib.request,urllib.error,urllib.parse,threading
_lock=threading.Lock(); _last=[0.0]
class RateLimited(Exception): pass
def _throttle(min_interval=0.55):
    with _lock:
        now=time.monotonic(); wait=_last[0]+min_interval-now
        if wait>0: time.sleep(wait)
        _last[0]=time.monotonic()
def fetch_json(url,timeout=30):
    _throttle()
    req=urllib.request.Request(url,headers={"User-Agent":"mfa-gap/0.1 research (public-signal measurement)","Accept":"application/json"})
    try:
        with urllib.request.urlopen(req,timeout=timeout) as r:
            raw=r.read(); return r.status,raw,json.loads(raw)
    except urllib.error.HTTPError as e:
        if e.code==429: raise RateLimited(url)
        return e.code,e.read() if hasattr(e,'read') else b'',None
def gem_url(name): return "https://rubygems.org/api/v1/gems/"+urllib.parse.quote(name,safe="")+".json"
def owners_url(name): return "https://rubygems.org/api/v1/gems/"+urllib.parse.quote(name,safe="")+"/owners.json"
def fetch_gem(name,with_owners=True):
    status,raw,payload=fetch_json(gem_url(name))
    rec={"name":name,"http_status":status,"sha256":hashlib.sha256(raw).hexdigest(),"bytes":len(raw)}
    if status!=200 or payload is None:
        rec.update({"_fetch_error":True,"payload":None,"owner_count":None,"owners_sha256":None})
        return rec
    rec["payload"]=payload
    if with_owners:
        s2,raw2,owners=fetch_json(owners_url(name))
        rec["owners_http_status"]=s2
        rec["owners_sha256"]=hashlib.sha256(raw2).hexdigest()
        # store count only: owners payload contains handles/emails we do not retain
        rec["owner_count"]=len(owners) if isinstance(owners,list) else None
    return rec
