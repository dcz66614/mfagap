# MfaGap (P075)
RubyGems MFA-requirement public-signal gap measurement + triage CLI.
Headline (2026-12-24, top-15,000 frame, n=550 stratified): truly-unresolved
(no credited `metadata.rubygems_mfa_required` signal under server Boolean cast and <=180M cumulative
downloads, so no account-level mandate dissolves the gap) frame-weighted
88.2% (FPC 95% CI 84.8-91.6%). Raw no-signal weighted 89.8%; mandate-covered
1.6%; signal-true 10.2%. Absence of signal does NOT mean owners lack MFA.
See RESULTS_SUMMARY.md, SPEC_FREEZE.md, results/summary.json (single source).
CLI: `mfa-gap rails bundler` (exit 1 iff any truly-unresolved, 2 on error).
Composition frame-weighted: 50-180M band is 4.3% of truly-unresolved
(not the unweighted 94/365); gradient anchored on signal-true
41.0/17.3/10.0/9.3% with rank-319 mandate truncation disclosed.
