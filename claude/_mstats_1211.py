# -*- coding: utf-8 -*-
"""November 2026 monthly: pooled statistics over state/corpus (no API calls). 2026-12-11 run."""
import json, glob, collections, re, sys, os, math
os.environ["PMRW_START"]="2026-11-01"; os.environ["PMRW_END"]="2026-11-30"; os.environ["PMRW_FIGDIR"]="build/_tmpfig"
sys.argv=['x']
import importlib
def load(m):
    P=[];E=[];days=[]
    for f in sorted(glob.glob("state/corpus/%s-*.json"%m)):
        j=json.load(open(f)); days.append((j["date"],len(j["PAPERS"]),len(j["EFFECTS"])))
        for p in j["PAPERS"]: p["_d"]=j["date"]; P.append(p)
        for e in j["EFFECTS"]: e["_d"]=j["date"]; E.append(e)
    return P,E,days
S,SE,sd=load("2026-11"); A,AE,ad=load("2026-10")
print("NOV issues",len(sd),"records",len(S),"effects",len(SE),"| OCT",len(ad),len(A),len(AE))
print("days",[(d[8:],n,e) for d,n,e in sd])
W=[("W45","01","07"),("W46","08","14"),("W47","15","21"),("W48","22","28"),("29-30","29","30")]
wk=lambda d: next(w for w,a,b in W if a<=d[8:]<=b)
dois=[p["doi"].lower() for p in S if p.get("doi")]; print("unique dois",len(set(dois)),"of",len(S),"dupes",[d for d,c in collections.Counter(dois).items() if c>1])
c=lambda L,k: collections.Counter(p[k] for p in L)
ss=c(S,"sub"); sa=c(A,"sub")
for k in sorted(ss|sa, key=lambda k:-ss[k]):
    print("  %-40s NOV %3d (%2.0f%%)  OCT %3d (%2.0f%%) | by week %s"%(k,ss[k],100*ss[k]/len(S),sa[k],100*sa[k]/len(A),[sum(1 for p in S if p["sub"]==k and wk(p["_d"])==w) for w,_,_ in W]))
print("week totals",[sum(1 for p in S if wk(p["_d"])==w) for w,_,_ in W])
ms=lambda L: sum(1 for p in L if p["sub"] in ("Sensing, forecasting & instrumentation","Exposure assessment & modelling"))
print("meas share by week",[ "%d/%d"%(sum(1 for p in S if wk(p["_d"])==w and p["sub"] in ("Sensing, forecasting & instrumentation","Exposure assessment & modelling")),sum(1 for p in S if wk(p["_d"])==w)) for w,_,_ in W], "month %d/%d"%(ms(S),len(S)), "oct %d/%d"%(ms(A),len(A)))
print("tier",c(S,"tier"),"oct",c(A,"tier"))
meta=[p for p in S if p["design"].startswith("Metadata only")]; print("metadata-only",len(meta), "%.0f%%"%(100*len(meta)/len(S)), "oct", sum(1 for p in A if p["design"].startswith("Metadata only")))
import plots_extra as X
B=[(p,X.basis(p)) for p in S]
print("basis all",collections.Counter(b for _,b in B).most_common())
lcs=[p for p,b in B if b=="Low-cost sensor / network"]; print("LCS",len(lcs),"by week",[sum(1 for p in lcs if wk(p["_d"])==w) for w,_,_ in W])
for p in lcs: print("   LCS",p["_d"][5:],p["tier"],p["sub"][:12],p["short"][:110])
hk=collections.Counter(X.kind(b) for p,b in B if p["sub"] not in X.MEAS_SIDE)
n=hk["measured"]+hk["modelled"]+hk["proxy"]; print("health kind",hk, "meas/mod/proxy %% %.0f/%.0f/%.0f n=%d"%(100*hk["measured"]/n,100*hk["modelled"]/n,100*hk["proxy"]/n,n))
for w,a,b in W:
    hh=collections.Counter(X.kind(bb) for p,bb in B if p["sub"] not in X.MEAS_SIDE and wk(p["_d"])==w); nn=hh["measured"]+hh["modelled"]+hh["proxy"]
    print("   ",w,"meas/mod/proxy",hh["measured"],hh["modelled"],hh["proxy"])
R=[e for e in SE if e.get("metric") in X.RATIO and e.get("lo") and e.get("hi") and e["lo"]>0 and e["hi"]>e["lo"] and e["est"]>0]
print("ratio",len(R),"incr",collections.Counter(X.incr(e) for e in R).most_common(), "sources",len({(e['_d'],e.get('src')) for e in R}))
harm=sum(1 for e in R if e["lo"]>1); prot=sum(1 for e in R if e["hi"]<1); print("harm",harm,"below",prot,"cross",len(R)-harm-prot)
print("metrics",collections.Counter(e["metric"] for e in SE).most_common()); print("with CI",sum(1 for e in SE if e.get("lo") is not None and e.get("hi") is not None))
x=[math.log(e["est"]) for e in R]; se=[max((math.log(e["hi"])-math.log(e["lo"]))/3.92,1e-4) for e in R]
import numpy as np
z=np.array(x)/np.array(se); pr=1/np.array(se); Am=np.vstack([np.ones_like(pr),pr]).T; coef,*_=np.linalg.lstsq(Am,z,rcond=None); res=z-Am@coef; s2=res@res/(len(z)-2); cov=s2*np.linalg.inv(Am.T@Am)
print("Egger %.2f SE %.2f n=%d"%(coef[0],math.sqrt(cov[0,0]),len(z)))
print("journals",collections.Counter(p["journal"] for p in S).most_common(14))
pre=[p for p in S if re.search(r"research square|medrxiv|biorxiv|arxiv|preprint|eartharxiv|ssrn|zenodo",p["journal"],re.I)]; print("preprints",len(pre),collections.Counter(p["journal"] for p in pre).most_common(6))
af=[p.get("affil","") for p in S]; print("affil filled",sum(1 for a in af if a and "not stated" not in a.lower()))
inst=collections.Counter()
for a in af:
    for part in set(x.strip().split(",")[0] for x in (a or "").split(";") if x.strip()):
        if part and "not stated" not in part.lower(): inst[part]+=1
print("inst",inst.most_common(25))
print("geo",collections.Counter(p["geo"].split("(")[0].strip() for p in S).most_common(15))
tA=[p for p in S if p["tier"]=="A"]; print("tierA n",len(tA))
json.dump([dict(d=p["_d"],doi=p["doi"],j=p["journal"],s=p["short"][:140],sub=p["sub"]) for p in tA],open("build/_tierA_nov.json","w"),indent=0)
for kw in ["ultrafine|particle number","black carbon|elemental carbon","oxidative potential","speciat|component|constituent|nitrate|sulfate","propagat|reference uncertain|gravimetric","leave-one-site|site-held|LOSO|spatially blocked","wildfire|smoke","self-heat|PurpleAir"]:
    hits=[p["_d"][5:]+":"+p["short"][:70] for p in S if re.search(kw,p["n"]+p["title"]+p["pm"],re.I)]
    print("KW",kw,len(hits))
