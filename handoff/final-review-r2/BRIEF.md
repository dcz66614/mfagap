# P075 MfaGap — Gemini final review R2 (revision of R1 REVISE)
Independent thinking required: do not defer to our framing; check the
numbers yourself against summary.json and the attachments, and say so
if a fix is cosmetic rather than real.
Coverage: you are reviewing the revised paper + results + CLI source +
unit-test report attached. If any attachment is unreadable, say which;
do not pretend to have read it.
R1 verdict was REVISE with 5 mandatory fixes. Point-by-point:
1. Section 4 / Figure 2 weighting: "a quarter sit in 50-180M" deleted.
   Composition now frame-weighted (ratio estimator, linearized SE in
   summary.json weighted_composition_truly_unresolved): bands <=1M
   60.5% (n=120), 1-10M 26.2% (106), 10-50M 9.1% (45), 50-180M 4.3%
   (94) of est. 13,230.7 truly-unresolved frame gems; 2025-2026
   latest 34.3% weighted; owner 0/1/>=2 = 4.2/66.7/29.1% weighted.
   Figure 2 plots weighted shares with sample n in labels.
2. Figure 1 redrawn: stratum 101-1000 labels uncrossed (20.0% above
   orange mandate point, 17.3% below blue signal point); legend moved
   below axes; visually checked in rendered PDF.
3. Gradient recalibrated: anchored on signal-true 41.0 -> 17.3 ->
   10.0 -> 9.3%. Rank-319 split added to summary.json + paper:
   ranks 101-319 frame 219/219 >180M, sample 37 (30 mandate, 7
   signal), truly 0% by construction; ranks 320-1000 sample 113,
   truly 94/113=83.2%, signal 16.8%, near strata 3-4 (90.0/90.7%).
4. Typesetting/citations/prior art/boolean: URL breaking via
   UrlOrds + emergencystretch (xurl absent in this TeX install; zero
   overfull hboxes, 6 pages); canonical dev.to URL for ronin13
   2026-11-16; provenance completed (Park, Lee, Kwon, IEEE S&P 2027,
   pp.1738-1755, DOI 10.1109/SP68766.2027.00092; 9.1% re-verified in
   abstract: PyPI 37.6 / npm 20.8 / RubyGems 9.1, 1,000/ecosystem,
   full text unread). NOVELTY_REVIEW adds RuboCop Gemspec/RequireMFA,
   DeepSource RB-S1001, Nesbitt 2026-08-18 survey, Safeguard consumer
   explainer. Server boolean verified from rubygems.org source
   (pusher.rb/version.rb: ActiveRecord::Type::Boolean.new.cast);
   case variants cast true/enforced; CLI aligned, tests updated;
   sample false/other=0 so headline unchanged; frozen definition
   retained with disclosed addendum in SPEC_FREEZE.
5. Single source: summary.json now carries weighted composition,
   rank319_split, pilot (n=48), owner_count_zero_all 56/550
   (55 aws-* + jmespath), reconciliation max case prebake (rank 6564,
   19.408%), census mandate examples, server_boolean_cast note.
   Drive folder renamed P075-mfagep -> P075-mfagap. This R2 pack
   includes CLI source (core.py, cli.py, fetch.py) and
   UNIT_TEST_REPORT.md (19 passed).
Headline unchanged: truly-unresolved 88.2% (FPC CI 84.8-91.6%),
365/550 unweighted secondary; never claims accounts lack MFA.
Still unverified: thoughtbot ~370 vs frame 319; Berkopec 75%
secondary, method unread; voluntary MFA/trusted publishing invisible
(headline is signal-gap upper bound); single-annotator audit;
novelty search targeted not systematic; top-15,000 frame, one day,
latest-version metadata only; owner_count=0 interpretation.
Please give FINAL_VERDICT: PASS / REVISE / FAIL literally.
请使用谷歌云盘以及任何需要的插件，如果有了的话就算了。
