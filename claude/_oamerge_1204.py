# Merge OpenAlex publication-date leg into _fresh.json (dedupe vs fresh/seen/corpus/rejected; title must name PM / air pollution / aerosol).
import json, sys, glob, re, html
D = sys.argv[1]; C = "cache/%s" % D
def nt(t):
    t = re.sub(r"<[^>]+>", " ", html.unescape(t or "")).lower()
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]", " ", t)).strip()
REL = re.compile(r"pm ?2\.?5|pm ?10|pm1\b|particulate|particle|aerosol|air pollut|air quality|smoke|black carbon|dust|soot", re.I)
seen = json.load(open("state/seen.json")); sp, sd = set(seen["pmid"]), set(k.lower() for k in seen["doi"])
for l in open("state/rejected.jsonl"):
    try: j = json.loads(l)
    except: continue
    if j.get("doi"): sd.add(j["doi"].lower())
    if j.get("pmid"): sp.add(str(j["pmid"]))
ct = set()
for f in glob.glob("state/corpus/*.json"):
    for p in json.load(open(f))["PAPERS"]: ct.add(nt(p["title"]))
fresh = json.load(open(C + "/_fresh.json"))
fd = {(f.get("doi") or "").lower() for f in fresh}; ft = {nt(f["title"]) for f in fresh}; fp = {str(f.get("pmid") or "") for f in fresh}
a = s = irr = 0
for r in json.load(open(C + "/openalex_conn.json")):
    if not REL.search(r["title"] or ""): irr += 1; continue
    if not r["doi"] or r["doi"] in sd or r["pmid"] in sp or nt(r["title"]) in ct: s += 1; continue
    if r["doi"] in fd or nt(r["title"]) in ft or (r["pmid"] and r["pmid"] in fp): continue
    fresh.append(dict(src="openalex_conn", pmid=r["pmid"], doi=r["doi"], title=html.unescape(r["title"]), nt=nt(r["title"]), journal=r["journal"],
                      authors=r["authors"], pubdate=r["pubdate"], abstract=r["abstract"])); fd.add(r["doi"]); ft.add(nt(r["title"])); a += 1
json.dump(fresh, open(C + "/_fresh.json", "w"), indent=1)
print(D, "openalex appended", a, "seen/rej/nodoi", s, "off-topic title", irr, "fresh now", len(fresh))
