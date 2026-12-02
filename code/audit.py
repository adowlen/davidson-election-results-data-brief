import pandas as pd, numpy as np, collections, json
df=pd.read_csv("data/elections_raw.csv")
out=[]
def log(s): out.append(str(s)); print(s)
log(f"rows={len(df)}")
log(f"server_count={json.load(open('data/pull_log.json'))['server_count']}")
for c in df.columns:
    log(f"COUNTER {c} nulls={int(df[c].isna().sum())} unique={df[c].nunique()}")
    if df[c].nunique()<=25:
        log("  "+str(collections.Counter(df[c].astype(str)).most_common(30)))
df["fs"]=pd.to_numeric(df["Failsafe_Votes"], errors="coerce")
df["pv"]=pd.to_numeric(df["Provisional_Votes"], errors="coerce")
sub=df[df["Total_Votes"].notna()].copy()
sub["mode"]=sub[["Absentee_Votes","Early_Votes","Poll_Votes"]].sum(axis=1)
sub["diff"]=sub["Total_Votes"]-sub["mode"]
log(f"rows_with_total={len(sub)} mode_gt_total={(sub['mode']>sub['Total_Votes']).sum()} mode_eq={(sub['diff']==0).sum()} mode_lt={(sub['diff']>0).sum()}")
both=sub[sub["fs"].notna()&sub["pv"].notna()]
log(f"failsafe/provisional present rows={len(both)} diff_equals_fs_plus_pv={int((both['diff']==both['fs']+both['pv']).sum())}")
no_total=df[df["Total_Votes"].isna()]
log(f"rows_total_null={len(no_total)} by election: {collections.Counter(no_total['Election_Name'])}")
log(f"early_only_null_total_rows early_sum={int(no_total['Early_Votes'].sum())} absentee_null={int(no_total['Absentee_Votes'].isna().sum())} poll_null={int(no_total['Poll_Votes'].isna().sum())}")
df["date"]=pd.to_datetime(df["Election_Date"], unit="ms").dt.date.astype(str)
log(f"distinct elections (name+date)={df.groupby(['Election_Name','date']).ngroups} date_range={df['date'].min()}..{df['date'].max()}")
log(f"total_votes negative={(df['Total_Votes']<0).sum()} early negative={(df['Early_Votes']<0).sum()}")
log("AUDIT PASS" if len(df)==3349 and (sub['mode']>sub['Total_Votes']).sum()==0 else "AUDIT CHECK")
open("data/audit_output.txt","w").write("\n".join(out)+"\n")
