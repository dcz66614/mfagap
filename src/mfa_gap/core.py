MANDATE_THRESHOLD=180_000_000
# Server rule verified 2026-12-24 in rubygems/rubygems.org source:
# app/models/pusher.rb `version_mfa_required?` and app/models/version.rb
# `rubygems_metadata_mfa_required?` both compute
# ActiveRecord::Type::Boolean.new.cast(metadata["rubygems_mfa_required"]).
# Rails Boolean cast: FALSE_VALUES -> False, empty string/None -> None,
# every other value -> True. Classification mirrors the server exactly.
_FALSE_VALUES={False,0,"0","f","F","false","FALSE","off","OFF"}
def _server_cast(v):
    if v is None or v=="":
        return None
    # bool is subclass of int in Python; True==1, False==0 -- handle first
    if v is True:
        return True
    if v is False:
        return False
    try:
        if v in _FALSE_VALUES:
            return False
    except TypeError:
        pass
    return True
def signal_class(payload):
    """Return (class, raw_value_repr, metadata_missing), server-cast aligned.
    'true' iff ActiveRecord::Type::Boolean cast is True (so case variants
    like "True"/"TRUE"/"1"/"yes" ARE enforced server-side and credited);
    'false' iff cast is False; 'absent' if key/metadata missing or cast nil.
    Preregistered exact-"true" definition is retained in SPEC_FREEZE; the
    sample contained 0 false/other values, so headline is unchanged."""
    if not isinstance(payload,dict):
        return ("fetch_error",None,True)
    md=payload.get("metadata")
    if not isinstance(md,dict):
        return ("absent",None,True)
    if "rubygems_mfa_required" not in md:
        return ("absent",None,False)
    v=md["rubygems_mfa_required"]
    cast=_server_cast(v)
    if cast is True:
        return ("true",repr(v),False)
    if cast is False:
        return ("false",repr(v),False)
    return ("absent",repr(v),False)

def classify(payload):
    """Classify one rubygems.org gem payload.
    truly_unresolved: no public MFA-requirement signal AND cumulative
    downloads <=180M (no account-level mandate dissolves the gap).
    mandate_covered: no signal but downloads >180M (owners mandated
    account-level MFA since 2022-08-15; not in headline).
    This measures a public-signal gap only; it never claims an account
    lacks MFA."""
    if not isinstance(payload,dict) or payload.get("_fetch_error"):
        return {"category":"fetch_error","signal":"fetch_error","downloads":None}
    sig,raw,md_missing=signal_class(payload)
    dl=payload.get("downloads")
    if sig=="true":
        cat="signal_true"
    elif isinstance(dl,(int,float)) and dl>MANDATE_THRESHOLD:
        cat="mandate_covered"
    elif isinstance(dl,(int,float)):
        cat="truly_unresolved"
    else:
        cat="fetch_error"
    return {"category":cat,"signal":sig,"raw_value":raw,
            "metadata_missing":md_missing,"downloads":dl,
            "version":payload.get("version"),
            "version_created_at":payload.get("version_created_at")}
