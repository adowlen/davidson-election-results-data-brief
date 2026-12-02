# Davidson County Election Results - How the County Votes, by Mode, 2016-2026 (Machine Readable brief, 2026-12-02)

Analysis of Metro Nashville's Davidson County Election Results Table (3,349 candidate rows, 30 elections, pulled 2026-12-02): how recorded candidate votes split into early, absentee, and Election Day (poll) votes, by election and election type. All shares are shares of candidate votes summed across the races on a ballot - not ballots cast or turnout (see stats.json unit note). Two 2022 elections record only early votes and are excluded from every share.

## Contents
- brief-draft.md - the brief
- stats.json - every figure in the brief
- sources.md - per-figure source audit
- verification.md - pre-flight audit record, methods checklist, verification ledger, story gate
- reviewer-notes.md - thesis (recorded before analysis) and challenge list
- charts/ - four data charts (matplotlib)
- hero.png - generated illustration with composited headline
- code/ - pull_data.py, audit.py, build_stats.py, charts.py, verify_independent.py, hero_composite.py
- data/ - elections_raw.csv (3,349 rows), audit_output.txt, pull_log.json, verify_independent_output.json

## Dependencies (matches code imports, sync gate section 10.3)
- pull_data.py: requests, pandas (plus standard library json, time)
- audit.py: pandas, numpy (plus standard library json, collections)
- build_stats.py: pandas, numpy (plus standard library json)
- charts.py: matplotlib (plus standard library json)
- verify_independent.py: standard library only (csv, json, collections)
- hero_composite.py: Pillow (plus standard library glob)

## Reproduce
python3 code/pull_data.py && python3 code/audit.py && python3 code/build_stats.py && python3 code/verify_independent.py && python3 code/charts.py

## License
Brief text and derived data products: CC BY 4.0 (see LICENSE). Underlying records are Metro Nashville government open data.

## Reuse and citation
Please cite: Machine Readable, "Davidson County votes early" (2026-12-02), https://github.com/adowlen/davidson-election-results-data-brief

Part of Machine Readable: https://adowlen.github.io/machine-readable/
