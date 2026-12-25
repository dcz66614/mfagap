# P075 MfaGap — SPEC FREEZE (preregistration)

Frozen 2026-12-24, after pilot, before main-sample outcomes were computed.

## Supersession
P075 originally registered 2026-11-29 as GraphTriage (GNN over-squashing
theory). Per 2026-12-24 strategy correction it is superseded by MfaGap.
Old Drive folder 1Xee7v_i_OWYpVdFxklEVgr_JU3K6sZB- left untouched.

## Pain point
Before installing a gem, a consumer/auditor can see only
`metadata.rubygems_mfa_required` (gemspec opt-in; when true, all owners
must have MFA to push). Absent/false does NOT mean owners lack MFA
(account-level voluntary MFA is invisible), and owners of gems with
>180M cumulative downloads are mandated account-level MFA since
2022-08-15. We measure the *public-signal gap* only; we never claim an
account lacks MFA or is compromisable.

## Frozen definitions
- signal `true`: metadata value is boolean true or exact string "true"
  (gemspec metadata values are strings; guide specifies `true`).
  Case variants / other values = `other_value`, NOT credited (server
  enforcement of variants unverified).
- signal `false`: boolean false or exact string "false".
- signal `absent`: key missing, or metadata missing/not an object
  (metadata-missing flagged separately).
- raw no-signal: signal != true (absent/false/other reported separately).
- mandate-covered: no-signal AND rubygems.org cumulative downloads
  > 180,000,000 (strict; exactly 180M is NOT covered).
- truly-unresolved (HEADLINE): no-signal AND downloads <= 180M.
- fetch_error (incl. 404): separate class, never in headline numerator;
  denominator handling disclosed in summary (rates over successfully
  fetched; fetch failures counted and listed).

## Frame and sample
Frame: ecosyste.ms packages API, registries/rubygems.org/packages,
sort=downloads order=desc, per_page=100, pages 1-150 (top 15,000),
fetched 2026-12-24, gzip, 4 concurrent page fetches, page raw sha256
recorded, extracted name/downloads(rank order verified monotonic,
15,000 unique, downloads_period=total for all). per_page=1000 was
rejected: payloads carry large repo_metadata (per_page=5 ~2.9MB raw);
per_page=100+gzip ~2MB/page. Frame downloads reconciled against
rubygems.org downloads for sampled gems in summary.json.
Strata: 1-100 census (n=100), 101-1000 / 1001-5000 / 5001-15000
random 150 each, seed 20261224, n=550.
Per gem: rubygems.org/api/v1/gems/{name}.json + owners.json (owner
count only retained; handles/emails not stored), request starts
>=0.55s apart (<=2 req/s), 429 stops, per-gem cache resumable,
snapshot.jsonl with sha256 of raw responses, offline reproducible.

## Pilot (pre-freeze, disclosed)
48 gems, 12/stratum, seed 20261225, fetched 2026-12-24 before freeze:
signal_true 12, mandate_covered 6, truly_unresolved 30 (62.5%
unweighted); by stratum truly-unresolved 0/12, 8/12, 12/12, 10/12;
signal absent 36, true 12, false 0, other 0. Not degenerate
(headline not near 0/100, gradient present). No protocol revision
after pilot. Pilot gems may overlap main sample via cache; main draw
is independent of pilot membership.

## Metrics
PRIMARY: truly-unresolved frame-weighted rate (stratum population
shares 100/900/4000/10000 of 15000) with stratified FPC 95% CI
(census stratum variance 0, no error bar); per-tier rates (Wilson for
sampled tiers, none for census); raw no-signal and mandate-covered
likewise as transparent contrasts. Unweighted pooled rate secondary.
Percentages from k/n directly. No threshold assertion if CI crosses it.
SECONDARY: signal class split (true/absent/false/other); composition
of truly-unresolved by signal, download band, latest-version year,
owner count; frame-vs-rubygems downloads reconciliation; count of
frame gems >180M.
AUDIT: random 40 truly-unresolved (seed 7502) + all false/other cases
(if <=40, else random 40 seed 7503): per-case read of raw metadata,
independent written reason in summary.json, single annotator disclosed.
BASELINE: no real external tool is run; the manifest-field identity
check (raw no-signal == metadata field != "true") is stated as such,
not packaged as a tool reproduction. CLI `mfa-gap` exit 1 iff any
checked gem truly-unresolved, 2 on fetch/usage error.

## R1 revision addendum (2026-12-24, post-freeze, disclosed)
Frozen definitions stand. Server rule ActiveRecord::Type::Boolean.new.cast (pusher.rb/version.rb); CLI aligned; sample false/other=0, headline identical. Composition frame-weighted; rank-319 decomposition added. No endpoint/frame/sample change.
