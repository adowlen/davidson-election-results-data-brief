# Sources - Davidson County Election Results brief, 2026-12-02

Single primary source for every figure: **Davidson County Election Results Table (Davidson_County_Election_Results_Table_view, ArcGIS FeatureServer layer 0)**, Metropolitan Government of Nashville and Davidson County, https://services2.arcgis.com/HdTo6HJqh92wn4D8/ArcGIS/rest/services/Davidson_County_Election_Results_Table_view/FeatureServer/0 - pulled 2026-12-02, server count 3,349, pulled rows 3,349 (data/elections_raw.csv, data/pull_log.json). All shares are derived from this service and labeled derived in the brief.

| Figure in brief | Fields | Basis |
|---|---|---|
| 3,349 rows; 30 elections, 2016-03-07 to 2026-11-03 | Election_Name, Election_Date | Name-plus-date groups; MAYOR SPECIAL ELECTION appears on two dates, kept separate |
| 2,996 usable rows; 353 excluded rows (2 elections) | Total_Votes null check | 2022-08-04 (278 rows) and 2022-11-08 (75 rows) record only Early_Votes |
| Pooled: 20,740,592 candidate votes; 55.62% early / 40.56% poll / 3.74% absentee / 0.08% residual | Total_Votes, Early_Votes, Poll_Votes, Absentee_Votes | All usable rows |
| Residual = failsafe + provisional (1,592 rows, exact on every row) | Failsafe_Votes, Provisional_Votes (string fields, parsed numeric) | Rows carrying both fields |
| Presidential generals 2016 / 2020 / 2024 shares and totals | Same mode fields | Election groups 2016-11-08, 2020-11-03, 2024-11-05 |
| Aug 2020 primary absentee 24.21% (222,392 of 918,544) | Absentee_Votes, Total_Votes | Election group 2020-08-06 |
| Type medians (early/poll by election type) | Election_Name grouping in code/build_stats.py | One observation per election; counts printed in the brief |
| HD52 special primary (4 rows, 1,767 votes, 0 early) and Berry Hill (5 rows, 166 votes) | All fields | Printed with counts; excluded from headline claims |

No second dataset is used. No figure is taken from any other publication.
