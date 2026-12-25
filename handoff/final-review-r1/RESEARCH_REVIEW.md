# Self-review (same agent, disclosed)
Weaknesses: (1) frame is ecosyste.ms mirror, one day, top-15k only;
downloads inflated by CI/bots. (2) Latest version's metadata only; a
gem may have set the flag in an older version and dropped it, or vice
versa - consumer sees latest, so this matches the pain point but is
not a history. (3) owner_count=0 for 56/550 (mostly aws-sdk-*) is an
API artefact we do not interpret; possibly org/trusted-publishing
ownership, unverified. (4) Voluntary account MFA invisible: headline
is an upper bound on "no MFA protection", exact for "no public signal
and no mandate". (5) Single annotator audit. (6) Novelty search was
targeted, not systematic. (7) Census stratum truly-unresolved is 0 by
construction (all top-100 >180M); gradient story rests on strata 2-4.
