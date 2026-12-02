# Verification - Davidson County Election Results brief, 2026-12-02

Python environment: system python3 (pandas 2.1.4, numpy, requests, matplotlib, Pillow verified importing together in one interpreter at run start).

## Thesis (story gate 13.1, recorded before the full analysis, in reviewer-notes.md)
Early voting, not Election Day, is Davidson County's main voting mode in high-turnout general elections, while Election Day still leads in most primaries and specials, and the 2020 absentee surge was temporary. The findings support it as written; no refinement was needed.

## Pre-flight audit
Script: code/audit.py. Output: data/audit_output.txt. Result: AUDIT PASS, run before build_stats, charts, and prose.

- Zero/null sentinel handling: Total_Votes, Absentee_Votes, and Poll_Votes are null on exactly 353 rows (the two 2022 elections below); Early_Votes has no nulls. Failsafe_Votes and Provisional_Votes are STRING fields (per the pick's build note and the service schema), null on 1,757 rows, parsed numeric in the audit. Null-total rows are excluded from every share numerator AND denominator and counted.
- Matched-vs-excluded sample (polarity/completeness check): on all 2,996 usable rows the three mode columns never exceed Total_Votes (mode sum greater than total on 0 rows; equal on 2,204; below on 792). On the 1,592 rows carrying both failsafe and provisional fields, Total minus mode sum equals failsafe plus provisional EXACTLY on every row - the residual is a named category, not error.
- The excluded population differs systematically and is flagged prominently in the brief: the 353 excluded rows are two complete elections (2022-08-04 State Primary and County General, 278 rows; 2022-11-08 State and Federal General Election, 75 rows) recording ONLY Early_Votes (2,479,287 early candidate votes). No mode share is computed for them and no 2022 general comparison is made.
- Numerator/denominator unit agreement: every share is candidate votes in one mode over total candidate votes for the same election (or the same stated pooled population); asserted in the audit and reproduced by the independent verifier.
- Categorical exhaustiveness: audit records Counters for every column used - Election_Name (23 distinct names, 30 name-plus-date elections), Race_Party (DEM 788, REP 436, null 2,125), Candidate_Party (DEM 877, NON 497, REP 475, IND 77, GEN 14, null 1,409), Election_ID (null on 1,471 pre-2022-ID rows - grouping therefore uses name plus date, never Election_ID alone), Precincts (161 or 179 on 3,159 rows; small counts on special-election rows). No hardcoded categorical filter is used anywhere except the brief's documented election-type grouping of election names in code/build_stats.py.
- No negative vote values in any mode or total column.

## Join hygiene (Section 10.2)
- No external join is performed; all groupings are internal to the single service.
- Physical scale: 3,349 candidate rows across 30 elections and 157 distinct Race_ID values; 20,740,592 candidate votes on usable rows - printed alongside the shares in the brief. Candidate votes are not ballots; no turnout denominator exists in the service.
- Built-in internal control group: the independent verifier's pooled totals and presidential-general shares reproduce stats.json exactly under a separate csv-only implementation (data/verify_independent_output.json), i.e. the parts sum to the whole.

## Methods checklist (Section 3)
- Base rates and exposure: shares are candidate-vote shares over the full recorded population of each election, not samples. No turnout, registration, or population exposure denominator exists in this service; the brief states prominently (second paragraph and Methods) that totals are not turnout and implies no turnout pattern.
- Direction of causality: no causal claim is made; the 2020 absentee shares are described, not attributed, and the "What this might mean" section carries the strongest alternatives (ballot-composition effect; recording-practice changes) alongside the reading.
- Category and definition changes over the window: checked. Election names are inconsistent in case across eras (e.g. "STATE PRIMARY COUNTY GENERAL" 2016-2018 vs "State Primary and County General" 2020-2026) - grouping is by name plus date with case preserved in stats.json and types assigned per group; the failsafe/provisional fields are populated on only 1,592 of 2,996 usable rows (a recording-coverage change across the window, flagged in the brief); two 2022 elections record only the early column (flagged prominently).
- Exact date range: 2016-03-07 through 2026-11-03, stated in the brief, stats.json, and Methods. All 30 elections predate the pull; there are no future-election shell rows in the pulled file (the pick's caution was checked: every election group carries recorded votes except the two 2022 groups, whose totals are null).
- Joins: none. Match-rate item not applicable.
- Small counts: the HD52 special primary (1,767 candidate votes, 4 rows) and Berry Hill municipal election (166 candidate votes, 5 rows) carry their counts at the point of use, are flagged, and are excluded from headline claims. Type medians built from 2-3 elections are printed with their counts.
- Official definitions: mode labels (Absentee, Early, Poll) and election names are the service's own field names and values; the brief uses them as recorded.

## Independent verification
Script: code/verify_independent.py (separate csv-only implementation, standard library). Output: data/verify_independent_output.json. PASS: all 7 checks pass - rows 3,349; usable rows 2,996; pooled early share 55.62 percent; mode never exceeds total; 2024 presidential-general early share 71.89 percent; 2020 presidential-general absentee share 11.06 percent; usable elections 28.

## Sync gate (Section 10.3)
- README dependency list matches code imports (requests/pandas for pull; pandas/numpy for audit and build; matplotlib for charts; Pillow for hero composite; standard library only for the verifier).
- Every number in brief-draft.md cross-checked against stats.json after the final build_stats run, including derived figures (1,085,525 / 1,510,073 = 71.89%; 222,392 / 918,544 = 24.21%; pooled 55.62 / 40.56 / 3.74 / 0.08).

## Story gate (Section 13)
- Thesis: above, recorded before the full analysis.
- Cold reader: COMPLETED 2026-12-02 (fresh reader, finished brief only). Return: (1) Point: "In Davidson County, most votes in big general elections are cast early rather than on Election Day, while Election Day still leads in primaries and special elections." (2) Most memorable number: "71.89 percent." (3) Bored/lost: the "Election Day still leads in primaries and specials" section. Story gate PASS: the returned point matches the recorded thesis in substance and the memorable number is the headline finding. The bored point is recorded; no figure was changed.
- Human-scale conversion: headline carries one, labeled derived - in the 2024 presidential general, about 72 of every 100 candidate votes recorded were cast early and about 24 of every 100 at the polls on Election Day (stats.json human_scale_derived).

## Hero check
hero.png was viewed after compositing, and again after a headline-overflow fix (auto-shrink added to code/hero_composite.py; subtitle and source lines shortened): generated illustration (a long early-voter line in teal dawn light stretching toward a courthouse, a short late group under a single amber streetlamp - the early-vs-Election-Day split drawn as a scene), headline composited over a gradient scrim in the clean top field, all four lines fully inside the frame and legible. PASS. Source art in hero_source/.

## Chart check
All four charts were viewed after rendering. Three rendering defects were found and fixed during the build: the presidential-generals chart title clipped at the right edge (titles shortened, fontsize set), the scatter chart's right-edge date labels clipped and its title misstating the HD52 point's position (x-limit expanded, labels offset inside the frame, title corrected to "far left"). Final renders are clean, with every chart labeling its shares as shares of recorded candidate votes.

## Privacy check
The brief names only aggregate vote figures and the service's own election and race labels from a public elections dataset. Candidate names appear only in the raw data file, as published by Metro; no individual voter data exists in the service or the package.
