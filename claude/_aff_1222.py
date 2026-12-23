# OpenAlex (public API) first/last-author institution+country for records with DOIs
import json,sys,urllib.request,time
D=sys.argv[1]; f=json.load(open("cache/%s/_fresh.json"%D))
for i in map(int,sys.argv[2].split(",")):
    try:
        w=json.loads(urllib.request.urlopen(urllib.request.Request("https://api.openalex.org/works/doi:"+f[i]["doi"],headers={"User-Agent":"PM-Research-Watch/1.0"}),timeout=30).read())
        a=w.get("authorships",[]); g=lambda z:"; ".join("%s, %s"%(x.get("display_name"),x.get("country_code")) for x in z.get("institutions",[])[:1]) or "|".join(z.get("raw_affiliation_strings",[])[:1])[:90]
        print(i, g(a[0]) if a else "", "||", g(a[-1]) if a else "")
    except Exception as e: print(i,"fail",e)
    time.sleep(1)
