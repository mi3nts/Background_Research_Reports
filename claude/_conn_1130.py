# -*- coding: utf-8 -*-
"""PubMed connector PMIDs (EDAT 2026/11/23-29; 2026-12-01 02Z run) -> esummary,
bucket by entrez date into cache/<day>/pubmed_connector_raw.json. EDAT 23 Nov (entered
after that harvest) folds into 24 Nov; merge dedups vs seen."""
import json, urllib.request, sys
IDS = sys.argv[1].split(",")
UA = {"User-Agent": "PM-Research-Watch/1.0 (research-digest bot)"}
out = {}
for i in range(0, len(IDS), 100):
    u = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&retmode=json&id=" + ",".join(IDS[i:i+100])
    j = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60).read())
    for uid in j["result"]["uids"]:
        r = j["result"][uid]
        ed = next((h["date"][:10].replace("/", "-") for h in r.get("history", []) if h["pubstatus"] == "entrez"), "")
        out.setdefault(ed, []).append(r)
for d, rs in sorted(out.items()):
    print(d, len(rs))
out.setdefault("2026-11-24", []).extend(out.pop("2026-11-23", []))
for d, rs in sorted(out.items()):
    if "2026-11-24" <= d <= "2026-11-29":
        json.dump(rs, open("cache/%s/pubmed_connector_raw.json" % d, "w"), indent=1)
        print("wrote", d, len(rs))
    else:
        print("UNBUCKETED", d, len(rs))
