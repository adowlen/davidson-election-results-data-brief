import requests, json, pandas as pd, time
BASE="https://services2.arcgis.com/HdTo6HJqh92wn4D8/ArcGIS/rest/services/Davidson_County_Election_Results_Table_view/FeatureServer/0"
cnt=requests.get(BASE+"/query", params={"where":"1=1","returnCountOnly":"true","f":"json"}).json()["count"]
rows=[]; offset=0
while True:
    r=requests.get(BASE+"/query", params={"where":"1=1","outFields":"*","orderByFields":"OBJECTID","resultOffset":offset,"resultRecordCount":2000,"f":"json"}).json()
    feats=r.get("features",[])
    if not feats: break
    rows.extend(f["attributes"] for f in feats); offset+=len(feats)
    if len(feats)<2000: break
pd.DataFrame(rows).to_csv("data/elections_raw.csv", index=False)
json.dump({"server_count":cnt,"pulled":len(rows),"source":BASE}, open("data/pull_log.json","w"), indent=1)
print("server",cnt,"pulled",len(rows))
