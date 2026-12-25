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

## R1 revision addendum
- Composition frame-weighted (ratio estimator, linearized SE in summary.json): <=1M 60.5%, 1-10M 26.2%, 10-50M 9.1%, 50-180M 4.3% of est. 13,230.7. Unweighted shares are design artefacts.
- Rank-319 split; ranks 320-1000 truly 83.2%; gradient on signal-true 41.0/17.3/10.0/9.3%.
- Server Boolean cast verified; CLI mirrors; frozen definition retained; 0 cases affected.
