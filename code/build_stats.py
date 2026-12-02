import pandas as pd, numpy as np, json
df=pd.read_csv("data/elections_raw.csv")
df["date"]=pd.to_datetime(df["Election_Date"], unit="ms").dt.date.astype(str)
def classify(name):
    n=name.lower()
    if "presidential general" in n or "presidential and state general" in n: return "Presidential general"
    if "state and federal general" in n or n.strip()=="state general election": return "State/federal general (non-presidential year)"
    if "metropolitan general" in n: return "Metro general"
    if "runoff" in n: return "Metro runoff"
    if "primary" in n or "preference" in n: return "Primary"
    return "Special / municipal"
elections={}
for (name,date), g in sorted(df.groupby(["Election_Name","date"]), key=lambda x: x[0][1]):
    sub=g[g["Total_Votes"].notna()]
    key=f"{date} {name}"
    if len(sub)==0:
        elections[key]={"election":name,"date":date,"type":classify(name),"rows":int(len(g)),"rows_with_total":0,"usable":False,
                        "note":"Total_Votes, Absentee_Votes and Poll_Votes are null on every row; only Early_Votes is recorded. Excluded from every mode share."}
        continue
    T=int(sub["Total_Votes"].sum()); E=int(sub["Early_Votes"].sum()); A=int(sub["Absentee_Votes"].sum()); P=int(sub["Poll_Votes"].sum())
    elections[key]={"election":name,"date":date,"type":classify(name),"rows":int(len(g)),"rows_with_total":int(len(sub)),"usable":True,
        "races":int(sub["Race_ID"].nunique()),"candidate_votes_total":T,"early":E,"absentee":A,"poll":P,"residual_other":T-E-A-P,
        "early_pct":round(100*E/T,2),"absentee_pct":round(100*A/T,2),"poll_pct":round(100*P/T,2),"residual_pct":round(100*(T-E-A-P)/T,2)}
tab=pd.DataFrame([v for v in elections.values() if v["usable"]])
type_median={}
for t,g in tab.groupby("type"):
    type_median[t]={"elections":int(len(g)),"early_pct_median":round(float(g["early_pct"].median()),2),
        "absentee_pct_median":round(float(g["absentee_pct"].median()),2),"poll_pct_median":round(float(g["poll_pct"].median()),2)}
sub=df[df["Total_Votes"].notna()]
T=int(sub["Total_Votes"].sum())
stats={
 "dataset":"Davidson County Election Results Table (Davidson_County_Election_Results_Table_view, ArcGIS FeatureServer layer 0), Metropolitan Government of Nashville and Davidson County",
 "snapshot_date":"2026-12-02","rows":int(len(df)),"server_count":3349,
 "unit":"one row = one candidate (or ballot option) in one race in one election, carrying that candidate's Total_Votes and its split into Absentee_Votes, Early_Votes and Poll_Votes. Summing rows in an election gives candidate votes across all races on that ballot, NOT ballots cast or turnout; a voter appears once per race they voted in. All mode shares in this brief are shares of recorded candidate votes, computed the same way for every election.",
 "date_range":"30 elections (Election_Name + Election_Date groups), 2016-03-07 through 2026-11-03, as recorded in the service pulled 2026-12-02. The service records MAYOR SPECIAL ELECTION on two dates (2018-05-01, 2 rows, and 2018-05-24, 20 rows); the two groups are kept separate, as recorded.",
 "rows_with_total":int(len(sub)),"rows_total_null_excluded":int(len(df)-len(sub)),
 "excluded_elections":["2022-08-04 State Primary and County General (278 rows)","2022-11-08 State and Federal General Election (75 rows)"],
 "usable_elections":int(len(tab)),
 "pooled_all_usable":{"candidate_votes_total":T,"early_pct":round(100*int(sub["Early_Votes"].sum())/T,2),"absentee_pct":round(100*int(sub["Absentee_Votes"].sum())/T,2),"poll_pct":round(100*int(sub["Poll_Votes"].sum())/T,2),"residual_pct":round(100*(T-int(sub["Early_Votes"].sum())-int(sub["Absentee_Votes"].sum())-int(sub["Poll_Votes"].sum()))/T,2)},
 "elections":elections,"type_medians":type_median,
 "presidential_generals":{k:{"early_pct":v["early_pct"],"absentee_pct":v["absentee_pct"],"poll_pct":v["poll_pct"],"candidate_votes_total":v["candidate_votes_total"]} for k,v in elections.items() if v.get("type")=="Presidential general"},
 "human_scale_derived":{"note":"In the 2024 presidential general, early votes were 1,085,525 of 1,510,073 candidate votes (71.89 percent, derived): about 72 of every 100 candidate votes recorded in that election were cast early, and about 24 of every 100 were cast at the polls on Election Day."}
}
json.dump(stats, open("stats.json","w"), indent=1)
print("usable elections", len(tab)); print(type_median)
