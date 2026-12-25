# P075 MfaGap — Final Review R1 Brief
Please review independently. Think independently and do not defer to
the authors' framing （独立思考，不要迎合）: if this is packaging of
existing advocacy/audit scripts rather than a real measurement/tool
contribution, say so and fail it.

## What this is
MfaGap: measurement of the RubyGems MFA-requirement public-signal gap
plus triage CLI `mfa-gap`. Signal = metadata.rubygems_mfa_required
(true/absent/false/other); headline truly-unresolved = no signal AND
cumulative downloads <=180M (owners above 180M are mandated
account-level MFA since 2022-08-15, dissolved out and reported as
mandate-covered contrast). We never claim accounts lack MFA.
Preregistered stratified sample n=550 from ecosyste.ms top-15,000
rubygems by total downloads (census 1-100, 150 each
101-1000/1001-5000/5001-15000, seed 20261224, fetched 2026-12-24,
<=2 req/s). P075 supersedes 2026-11-29 GraphTriage registration;
old Drive folder untouched.

## Coverage statement （覆盖声明）
Attachments (8): paper.pdf, paper.tex, RESULTS_SUMMARY.md,
summary.json, SPEC_FREEZE.md, NOVELTY_REVIEW.md, METHOD_NOTE.md,
RESEARCH_REVIEW.md. summary.json is the single source for numbers.
Source, tests, snapshot data and release zip are in the Drive
project folder P075-mfagep; if you cannot read an attachment, say
which one rather than assuming its content.

## Main results (incl. negative)
HEADLINE truly-unresolved frame-weighted 88.2% (FPC 95% CI
84.8-91.6%); unweighted 365/550=66.4% (secondary).
Contrasts weighted: raw no-signal 89.8% (86.4-93.2%),
mandate-covered 1.6% (1.2-2.0%), signal-true 10.2% (6.9-13.6%).
Per stratum truly-unresolved 0/100 (census, no CI), 94/150,
135/150, 136/150. Signal classes true 96 / absent 454 / false 0 /
other 0. Fetch errors 0. Manual audit random 40 truly-unresolved
40/40 correct (single annotator); false-class audit vacuous (0 cases).
No external tool run; raw no-signal is the manifest-field identity
check, stated as such. Pilot 48 disclosed in SPEC_FREEZE.

## Live prior-art check (2026-12-24)
Full detail in NOVELTY_REVIEW.md. Key sources:
- https://thoughtbot.com/blog/lets-enable-mfa-for-all-ruby-gems
- https://community.benhalpern.com/ronin13/my-sandbox-could-only-reach-3-package-registries-for-16-weeks-this-week-it-reached-8-and-one-of-4l06
- https://guides.rubygems.org/mfa-requirement-opt-in/
- https://guides.rubygems.org/using-mfa-in-command-line/
- https://blog.rubygems.org/2022/08/15/requiring-mfa-on-popular-gems.html
- https://store.computer.org/csdl/proceedings-article/sp/2027/553600b738/2lvCVsF0cPC

## Unverified list （未核实清单）
1. thoughtbot "about 370 gems >180M" vs our frame count 319: unresolved.
2. Berkopec 75% vulnerable estimate: secondary citation, method unread.
3. Server enforcement of case-variant metadata values unverified
   (not credited).
4. owner_count=0 for 56/550 (aws-sdk concentrated): API artefact,
   interpretation unverified.
5. Voluntary account MFA / trusted-publishing protection invisible;
   headline is signal gap, upper bound on no-MFA.
6. Single annotator audit; novelty search targeted not systematic;
   one day, top-15k frame only; latest version metadata only.
7. benhalpern post exact date not re-verified on page; RubyGems
   trusted-publishing adoption rate: no verified figure, none claimed.

## Verdict requested
End your reply with exactly one of these literal lines:
FINAL_VERDICT: PASS
FINAL_VERDICT: REVISE
FINAL_VERDICT: FAIL
If REVISE, list blocking items numbered. If FAIL on
novelty/packaging grounds, say so explicitly.

请使用谷歌云盘以及任何需要的插件，如果有了的话就算了。
