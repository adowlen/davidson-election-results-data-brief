import csv, json, collections
rows=list(csv.DictReader(open("data/elections_raw.csv")))
checks={}
checks["rows"]=len(rows)==3349
sub=[r for r in rows if r["Total_Votes"] not in ("", None)]
checks["rows_with_total"]=len(sub)==2996
T=sum(float(r["Total_Votes"]) for r in sub); E=sum(int(r["Early_Votes"]) for r in sub); A=sum(float(r["Absentee_Votes"]) for r in sub); P=sum(float(r["Poll_Votes"]) for r in sub)
checks["pooled_early_pct"]=round(100*E/T,2)==55.62
checks["mode_never_exceeds_total"]=all(int(r["Early_Votes"])+float(r["Absentee_Votes"])+float(r["Poll_Votes"])<=float(r["Total_Votes"]) for r in sub)
stats=json.load(open("stats.json"))
pg=stats["presidential_generals"]
checks["pg2024_early"]=pg[[k for k in pg if k.startswith("2024")][0]]["early_pct"]==71.89
checks["pg2020_absentee"]=pg[[k for k in pg if k.startswith("2020")][0]]["absentee_pct"]==11.06
checks["usable_elections"]=stats["usable_elections"]==28
out={"pass":all(checks.values()),"checks":checks,"pooled_total":T}
json.dump(out, open("data/verify_independent_output.json","w"), indent=1)
print(out)
