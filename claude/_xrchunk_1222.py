# Crossref leg in slices (device_bash kills calls >180 s): python3 _xrchunk_1222.py <day> <start> <stop>; merges into crossref_journals.json
import sys, json, os, harvest as H
d, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
f = "cache/%s/crossref_journals.json" % d
out = json.load(open(f)) if os.path.exists(f) else []
done = {it["_issn"] for it in out}
items = list(H.JOURNALS.items())[a:b]
H.JOURNALS = {k: v for k, v in items if k not in done}
new = H.crossref_sensing(d, d)
json.dump(out + new, open(f, "w")); print("journals", len(H.JOURNALS), "new", len(new), "total", len(out + new), "of", len(items))
