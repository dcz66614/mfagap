# Novelty / saturation review (live check 2026-12-24)

All URLs below were returned by live web search and read in snippet/full
on 2026-12-24 unless marked unverified. Unverified references were
removed from claims.

## Nearest neighbours
1. thoughtbot, "Let's enable MFA for all Ruby gems", 2026-04-21.
   https://thoughtbot.com/blog/lets-enable-mfa-for-all-ruby-gems
   Advocacy + audit script for one's own Gemfile (Nate Berkopec's
   script); states >180M threshold covers "about 370 gems out of over
   190,000", cites Berkopec estimate 75% of gems vulnerable. No
   preregistered stratified measurement, no absent/false split, no
   mandate-dissolution accounting. Our frame finds 319 gems >180M in
   the top 15,000 (gems below rank 15,000 have <=158,303 downloads, so
   cannot exceed 180M): the "about 370" figure does not reconcile with
   our 2026-12-24 frame and is reported as a discrepancy, not adopted.
2. ronin13, DEV Community, 2026-11-16 (canonical dev.to URL verified 2026-12-24):
   https://dev.to/ronin13/my-sandbox-could-only-reach-3-package-registries-for-16-weeks-this-week-it-reached-8-and-one-of-4l06
   Hand-check of 17 gems; notes bundler/rake/json/aws-sdk absent flag
   despite huge downloads; explicitly unverified whether account-level
   MFA is on. Small convenience sample, no sampling frame.
3. RubyGems guides (official, primary):
   https://guides.rubygems.org/mfa-requirement-opt-in/ (opt-in via
   metadata.rubygems_mfa_required=true; all owners must enable MFA)
   https://guides.rubygems.org/using-mfa-in-command-line/ (>180M
   cumulative downloads owners must enable MFA)
   https://blog.rubygems.org/2022/08/15/requiring-mfa-on-popular-gems.html
   (enforcement from 2022-08-15; reminders from 165M)
4. Attestation neighbour: "The Illusion of Provenance" (IEEE S&P 2027
   proceedings listing, read 2026-12-24):
   https://store.computer.org/csdl/proceedings-article/sp/2027/553600b738/2lvCVsF0cPC
   1,000 widely used packages x 8 ecosystems; RubyGems attestation
   coverage 9.1%. Different signal (provenance attestation, not MFA
   requirement), different frame; shows registry-signal measurement is
   an active genre but does not measure this field.
5. Registry security scorecards (e.g. SSCSS deck
   https://on.notist.cloud/pdf/deck-b7f8c4de53d00925.pdf, read
   2026-12-24): registry-level policy grading, not per-gem signal
   prevalence. OpenSSF Scorecard has no per-gem MFA-requirement check
   that we verified; claim limited to "none found in this search".

## Increment (narrowed)
Preregistered stratified measurement (census 1-100 + 150x3, seed
20261224) of the three-class public signal (true/absent/false, plus
other_value), with mandate dissolution (>180M) removed from the
headline and shown as contrast, FPC-weighted CI, per-case manual
audit, and a triage CLI whose exit code uses the dissolved headline.
Packaging self-check: the field, the opt-in and audit-script idea are
prior art (items 1-3); if the reviewer judges a stratified prevalence
measurement + dissolution accounting + CLI to be packaging rather
than contribution, that is a legitimate FAIL ground and we ask for it
to be stated as such.

## Unverified
- Berkopec 75% estimate: secondary citation only, method not read.
- thoughtbot "about 370" vs our 319: unresolved discrepancy.
- Whether case-variant metadata values are enforced server-side.
- Trusted-publishing adoption rate for RubyGems: no verified figure
  found in this search; none claimed.

## R1 revision addendum (2026-12-24): missed neighbours now covered
- RuboCop `Gemspec/RequireMFA` (added 1.23, changed 1.40): static gemspec check; docs verified live 2026-12-24. Author-side lint, no prevalence measurement.
- DeepSource RB-S1001: static MFA-in-gemspec rule, verified live 2026-12-24.
- Andrew Nesbitt, "Two-Factor Authentication Across Package Registries", 2026-08-18, https://nesbitt.io/2026/08/18/two-factor-authentication-across-package-registries.html - policy survey (180M mandate since Aug 2022, per-gem flag), no stratified prevalence.
- Safeguard consumer explainer (reviewed Oct 2026), https://safeguard.sh/resources/blog/rubygems-mfa-and-trusted-publishing-what-they-change-for-consumers - no frame measurement.
- Provenance: Sangkyoung Park, Jiyong Lee, Hyunsoo Kwon, IEEE S&P 2027, pp. 1738-1755, DOI 10.1109/SP68766.2027.00092; abstract re-read 2026-12-24: PyPI 37.6%, npm 20.8%, RubyGems 9.1%, 1,000 packages/ecosystem; full text not read.
- Server boolean: rubygems.org pusher.rb/version.rb ActiveRecord::Type::Boolean.new.cast; FALSE_VALUES/empty/nil false/nil, all other values incl. "True" cast true/enforced. CLI aligned; 0 sample cases.
Verdict unchanged: lints/surveys/explainers vs stratified prevalence with mandate dissolution; increment honestly narrow.
