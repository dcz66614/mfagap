# Unit test report (R2 PASS close-out)
Command: python3 -m pytest tests -q
Date: 2026-12-24
Result: 20 passed
Test source included in release: tests/test_core.py, tests/test_fetch_cli.py
Coverage: server Boolean cast (case variants credited, false variants,
empty/nil absent), exact 180M boundary, mandate dissolution, missing
metadata, non-dict metadata, fetch error/404/429, CLI exit codes 0/1/2
(incl. HTTP 200 malformed payload lacking downloads -> exit 2).
