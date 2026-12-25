# Method note
See SPEC_FREEZE.md (frozen before main outcomes). Key choices:
- Downloads for mandate classification: rubygems.org payload (the
  registry that enforces), not frame downloads; disagreements counted
  in summary.json reconciliation.
- Owner count from owners.json; handles/emails deliberately not stored.
- Weighted CI: stratified, FPC, census stratum variance 0.
- Baseline honesty: no external tool run; raw no-signal is by
  construction the manifest-field identity check. Nate Berkopec's
  Gemfile audit script (via thoughtbot) was not run; we do not claim
  reproduction of it.
- Single annotator manual audit; reasons per case in summary.json.
