# OpenAlex publication-date leg via the public API (same filter the connector accepts); per day, two axes.
import json, sys, urllib.request, urllib.parse, time, os
Q = {"sensing": '("low-cost sensor" OR "particulate matter sensor" OR "PM2.5 sensor" OR "optical particle counter" OR PurpleAir OR "sensor calibration") AND (PM2.5 OR particulate OR aerosol)',
     "health": '("PM2.5" OR "particulate matter" OR "fine particulate" OR "wildfire smoke") AND (health OR mortality OR exposure OR disease OR risk)'}
def inv(ix):
    if not ix: return ""
    w = sorted((p, k) for k, ps in ix.items() for p in ps); return " ".join(k for _, k in w)
for d in sys.argv[1:]:
    f = 'cache/%s/openalex_conn.json' % d
    out = json.load(open(f)) if os.path.exists(f) else []
    for ax, q in Q.items():
        u = "https://api.openalex.org/works?per-page=50&search=%s&filter=from_publication_date:%s,to_publication_date:%s,type:article|preprint|review" % (urllib.parse.quote(q), d, d)
        if any(o["axis"] == ax for o in out): print(d, ax, "cached"); continue
        j = None
        for t in range(4):
            try: j = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "PM-Research-Watch/1.0"}), timeout=60).read()); break
            except Exception as e: print(d, ax, "retry", e); time.sleep(8 * (t + 1))
        time.sleep(3)
        if j is None: print(d, ax, "FAIL"); continue
        for w in j["results"]:
            out.append(dict(axis=ax, id=w["id"], doi=(w.get("doi") or "").replace("https://doi.org/", "").lower(), title=w.get("title") or "",
                journal=((w.get("primary_location") or {}).get("source") or {}).get("display_name", ""), pubdate=w.get("publication_date"),
                created=w.get("created_date"), pmid=(w.get("ids") or {}).get("pmid", "").split("/")[-1],
                authors="; ".join(a["author"]["display_name"] for a in w.get("authorships", [])[:4]), abstract=inv(w.get("abstract_inverted_index"))))
        print(d, ax, j["meta"]["count"], len(j["results"]))
    json.dump(out, open("cache/%s/openalex_conn.json" % d, "w"), indent=1)
