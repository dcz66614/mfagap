import mfa_gap.fetch as F, mfa_gap.cli as C, pytest
def test_429_raises(monkeypatch):
    import urllib.error
    def boom(req,timeout=30): raise urllib.error.HTTPError(req.full_url,429,"rl",{},None)
    monkeypatch.setattr(F.urllib.request,"urlopen",boom)
    with pytest.raises(F.RateLimited): F.fetch_json("https://rubygems.org/api/v1/gems/x.json")
def test_404_record(monkeypatch):
    monkeypatch.setattr(F,"fetch_json",lambda url,**k:(404,b"not found",None))
    rec=F.fetch_gem("nope"); assert rec["_fetch_error"] and rec["http_status"]==404
def test_cli_exit_codes(monkeypatch):
    payloads={"good":{"metadata":{"rubygems_mfa_required":"true"},"downloads":10},
              "gap":{"metadata":{},"downloads":10},
              "big":{"metadata":{},"downloads":200_000_000}}
    monkeypatch.setattr(C,"fetch_gem",lambda name,with_owners=True:{"name":name,"http_status":200,"payload":payloads[name],"owner_count":1})
    assert C.main(["good"])==0
    assert C.main(["big"])==0
    assert C.main(["good","gap"])==1
def test_cli_404_exit2(monkeypatch):
    monkeypatch.setattr(C,"fetch_gem",lambda name,with_owners=True:{"name":name,"http_status":404,"_fetch_error":True,"payload":None})
    assert C.main(["nope"])==2
def test_cli_malformed_200_exit2(monkeypatch):
    # HTTP 200 but payload lacks downloads -> classify fetch_error -> exit 2
    monkeypatch.setattr(C,"fetch_gem",lambda name,with_owners=True:{"name":name,"http_status":200,"payload":{"metadata":{}},"owner_count":None})
    assert C.main(["weird"])==2
