# P075 MfaGap — Final Review R2

- Reviewer: Gemini (Neon High), same conversation as R1:
  https://gemini.google.com/app/9f90efae8bc6430c
- R1: FINAL_VERDICT: REVISE, 2026-12-24 13:03 GMT (5 mandatory fixes)
- R2: **FINAL_VERDICT: PASS**, 2026-12-24 13:12 GMT

## Basis (reviewer, paraphrased)
All 5 R1 blocking items closed substantively: frame-weighted
composition (50-180M band 4.3%, not "a quarter"), Figure 1 labels
uncrossed, gradient anchored on signal-true with rank-319 split,
citations/prior art completed, server Boolean cast verified from
rubygems.org source, summary.json single source completed, CLI
source auditable. Contribution honestly bounded to preregistered
stratified measurement + mandate dissolution + light triage script;
never claims accounts lack MFA. Headline truly-unresolved
frame-weighted 88.2% (FPC 95% CI 84.8-91.6%).

## Non-blocking items fixed at close-out (2026-12-24)
1. Figure 1 right-edge tick crop: savefig bbox_inches="tight",
   pad_inches=0.25; visually rechecked, "5001-15000" fully visible.
2. NOVELTY_REVIEW stale Unverified entry (case-variant enforcement)
   removed; superseded by R1 addendum source verification.
3. cli.py: classify() category="fetch_error" (e.g. HTTP 200 payload
   lacking downloads) now sets exit code 2; regression test added
   (20 tests passed).
4. Unit-test source (tests/test_core.py, tests/test_fetch_cli.py)
   confirmed inside release zip; UNIT_TEST_REPORT updated to 20
   passed and states test source location. Packaging also excludes
   .pytest_cache and LaTeX aux/log/out.

## Disclosed boundaries (unchanged)
Voluntary account MFA / trusted publishing invisible (headline is a
public-signal-gap upper bound); single-annotator audit; targeted
novelty search; one-day top-15,000 frame; provenance paper abstract
only. Not pushed to GitHub; public release awaits Sam's approval.
