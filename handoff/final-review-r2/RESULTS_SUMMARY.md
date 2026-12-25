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
Signal-true per stratum: 41/100 (41.0%), 26/150 (17.3%), 15/150
(10.0%), 14/150 (9.3%) — behavioural gradient anchor.
Mandate-covered: 59/100, 30/150, 0/150, 0/150.
Gradient caveat: mandate line at frame rank 319 (180,297,860
downloads; rank 320 = 179,692,889), inside stratum 2. Ranks 101-319:
frame 219/219 above 180M, sample 37 (30 mandate-covered, 7
signal-true), truly-unresolved 0% by construction. Ranks 320-1000:
frame 681, sample 113 (94 truly-unresolved = 83.2%, 19 signal-true
= 16.8%), close to strata 3-4 (90.0%, 90.7%).
Composition of truly-unresolved, frame-weighted (estimated frame
total 13,230.7; sample n in brackets): all absent (false 0);
download bands <=1M 60.5% (120), 1-10M 26.2% (106), 10-50M 9.1%
(45), 50-180M 4.3% (94) — unweighted 94/365=25.8% is a design
artefact, not frame composition; latest version 2025-2026: 34.3%
weighted (165/365); owner_count weighted 0: 4.2% (48), 1: 66.7%
(191), >=2: 29.1% (126); metadata missing 0. Full-sample
owner_count=0: 56/550 (48 truly-unresolved + 8 mandate-covered;
55 aws-* gems + jmespath).
Frame gems >180M: 319 (thoughtbot "about 370" does not reconcile;
see NOVELTY_REVIEW). Frame-vs-rubygems downloads median rel. diff
0.055%, max 19.408% (prebake, rank 6564, frame 946,725 vs rubygems
1,130,470), mandate-class disagreements 0.
Pilot (n=48, seed 20261225, pre-freeze): signal-true 12,
mandate-covered 6, truly-unresolved 30; by stratum truly 0/8/12/10.
Server boolean: rubygems.org pusher.rb/version.rb compute
ActiveRecord::Type::Boolean.new.cast(metadata["rubygems_mfa_required"])
(verified 2026-12-24); case variants cast true and are enforced;
CLI aligned; sample false/other = 0, headline unchanged.
Manual audit: random 40 truly-unresolved, 40/40 correct (single
annotator); false/other cases in sample 0, audit vacuous there.
Baseline: no external tool run; raw no-signal is the manifest-field
identity check, stated as such.
Interpretation limit: this is a public-signal gap. Owners may have
voluntary account MFA invisible to consumers; we do not claim accounts
lack MFA or are compromisable.
