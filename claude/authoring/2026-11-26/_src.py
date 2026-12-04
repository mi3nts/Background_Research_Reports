# -*- coding: utf-8 -*-
# Bibliographic fields copied from the harvest cache only (no hand-written DOIs).
import json, re
_F = json.load(open("cache/2026-11-26/_fresh.json", encoding="utf-8"))
_G = {}; exec(open("authoring/2026-11-26/_aff.py", encoding="utf-8").read(), _G); _A = _G["A"]
def R(i, **k):
    r = _F[i]
    t = re.sub(r"\s+", " ", r["title"]).strip()
    j = re.sub(r"\s+", " ", r["journal"]).replace("&amp;", "&").strip()
    d = dict(pmid=r.get("pmid", "") or "", doi=r["doi"].lower(), journal=j, title=t)
    if i in _A: d["affil"] = _A[i]
    d.update(k)
    import unicodedata as _u
    for _k,_v in list(d.items()):
        if isinstance(_v,str):
            _v=_u.normalize('NFC',_v)
            for _a,_b in {'\u2082':'2','\u2085':'5','\u2010':'-','\u2019':"'",'\u2012':'-'}.items(): _v=_v.replace(_a,_b)
            d[_k]=_v
    return d
