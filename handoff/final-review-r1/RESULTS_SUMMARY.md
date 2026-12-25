# P075 MfaGap — Results summary (single source: results/summary.json)
Fetched 2026-12-24. Frame: ecosyste.ms rubygems top 15,000 by total
downloads. Sample n=550 (census 1-100; 150 each 101-1000/1001-5000/
5001-15000, seed 20261224). Fetch errors 0/550.
Counts: signal_true 96, mandate_covered 89, truly_unresolved 365.
Signal classes: true 96, absent 454, false 0, other_value 0.
HEADLINE truly-unresolved frame-weighted 88.20% (FPC 95% CI
84.84-91.57%); unweighted 365/550 = 66.36% (secondary).
Contrasts weighted: raw no-signal 89.80% (86.44-93.15%),
mandate-covered 1.59% (1.24-1.95%), signal-true 10.20% (6.85-13.56%).
Per stratum truly-unresolved: 0/100 (0.0%, census, no CI),
94/150 (62.67%), 135/150 (90.0%), 136/150 (90.67%).
Signal-true per stratum: 41/100, 26/150, 15/150, 14/150.
Mandate-covered: 59/100, 30/150, 0/150, 0/150.
Composition of 365 truly-unresolved: all absent (false 0);
download bands <=1M 120, 1-10M 106, 10-50M 45, 50-180M 94;
latest version 2025-2026: 165/365; owner_count 0: 48, 1: 191, >=2: 126;
metadata missing 0.
Frame gems >180M: 319 (thoughtbot "about 370" does not reconcile;
see NOVELTY_REVIEW). Frame-vs-rubygems downloads median rel. diff
0.055%, max 19.4% (prebake, small gem), mandate-class disagreements 0.
Manual audit: random 40 truly-unresolved, 40/40 correct (single
annotator); false/other cases in sample 0, audit vacuous there.
Baseline: no external tool run; raw no-signal is the manifest-field
identity check, stated as such.
Interpretation limit: this is a public-signal gap. Owners may have
voluntary account MFA invisible to consumers; we do not claim accounts
lack MFA or are compromisable.
