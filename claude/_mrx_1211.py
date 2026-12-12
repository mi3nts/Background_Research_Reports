# medRxiv connector leg (epidemiology, 4-10 Dec): append on-topic preprints to the day's _fresh.json with abstract from api.medrxiv.org
import json,sys,urllib.request,re
for doi,day in [a.split("@") for a in sys.argv[1:]]:
    j=json.loads(urllib.request.urlopen("https://api.medrxiv.org/details/medrxiv/"+doi,timeout=60).read())["collection"][-1]
    f="cache/%s/_fresh.json"%day; fr=json.load(open(f))
    if any((r.get("doi") or "").lower()==doi for r in fr): print("dup",doi); continue
    t=j["title"]; nt=re.sub(r"\s+"," ",re.sub(r"[^a-z0-9 ]"," ",t.lower())).strip()
    fr.append(dict(src="medrxiv_conn",pmid="",doi=doi,title=t,nt=nt,journal="medRxiv",authors="; ".join(j["authors"].split("; ")[:4]),pubdate=j["date"],abstract=j["abstract"]))
    json.dump(fr,open(f,"w"),indent=1); print("added",day,doi,len(fr))
