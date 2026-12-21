# -*- coding: utf-8 -*-
"""PubMed connector PMIDs (EDAT 2026/12/12-20; 2026-12-21 run) -> esummary,
bucket by entrez date into cache/<day>/pubmed_connector_raw.json (12-20 Dec)."""
import json, urllib.request, sys, os, time
IDS = sys.argv[1].split(",")
UA = {"User-Agent": "PM-Research-Watch/1.0 (research-digest bot)"}
DAYS = ["2026-12-%02d" % i for i in range(12, 21)]
out = {}
for i in range(0, len(IDS), 100):
    u = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&retmode=json&id=" + ",".join(IDS[i:i+100])
    j = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60).read())
    for uid in j["result"]["uids"]:
        r = j["result"][uid]
        ed = next((h["date"][:10].replace("/", "-") for h in r.get("history", []) if h["pubstatus"] == "entrez"), "")
        out.setdefault(ed, []).append(r)
    time.sleep(0.5)
out.setdefault("2026-12-12", []).extend(out.pop("2026-12-11", []))  # late EDAT-11 Dec folds into 12 Dec
for d, rs in sorted(out.items()):
    if d in DAYS:
        os.makedirs("cache/%s" % d, exist_ok=True)
        json.dump(rs, open("cache/%s/pubmed_connector_raw.json" % d, "w"), indent=1)
        print("wrote", d, len(rs))
    else:
        print("UNBUCKETED", d, len(rs))
