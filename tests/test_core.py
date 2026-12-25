from mfa_gap.core import classify, signal_class
def P(md,dl=1000): return {"metadata":md,"downloads":dl,"version":"1.0"}
def test_true_string(): assert classify(P({"rubygems_mfa_required":"true"}))["category"]=="signal_true"
def test_true_bool(): assert classify(P({"rubygems_mfa_required":True}))["category"]=="signal_true"
def test_false_string(): c=classify(P({"rubygems_mfa_required":"false"})); assert c["signal"]=="false" and c["category"]=="truly_unresolved"
def test_false_bool(): assert signal_class(P({"rubygems_mfa_required":False}))[0]=="false"
def test_absent(): assert signal_class(P({"homepage_uri":"x"}))[0]=="absent"
def test_case_variant_credited_server_cast():
    # rubygems.org: ActiveRecord::Type::Boolean.new.cast -- all non-FALSE_VALUES truthy
    for v in ["True","TRUE"," true","1","yes","t","on"]:
        c=classify(P({"rubygems_mfa_required":v})); assert c["signal"]=="true" and c["category"]=="signal_true",v
def test_false_variants_server_cast():
    for v in ["false","FALSE","f","F","0",0,"off","OFF"]:
        c=classify(P({"rubygems_mfa_required":v})); assert c["signal"]=="false" and c["category"]=="truly_unresolved",v
def test_empty_value_absent():
    for v in ["",None]:
        c=classify(P({"rubygems_mfa_required":v})); assert c["signal"]=="absent" and c["category"]=="truly_unresolved",v
def test_metadata_missing():
    c=classify({"downloads":5}); assert c["signal"]=="absent" and c["metadata_missing"] and c["category"]=="truly_unresolved"
def test_metadata_not_dict(): assert classify({"metadata":"x","downloads":5})["category"]=="truly_unresolved"
def test_exactly_180m_not_mandate(): assert classify(P({},180_000_000))["category"]=="truly_unresolved"
def test_above_180m_mandate(): assert classify(P({},180_000_001))["category"]=="mandate_covered"
def test_true_above_180m(): assert classify(P({"rubygems_mfa_required":"true"},10**9))["category"]=="signal_true"
def test_fetch_error(): assert classify({"_fetch_error":True})["category"]=="fetch_error"
def test_downloads_missing(): assert classify({"metadata":{}})["category"]=="fetch_error"
