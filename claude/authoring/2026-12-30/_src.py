# -*- coding: utf-8 -*-
# Bibliographic fields copied from the harvest cache only (no hand-written DOIs).
import json, re
_F = json.load(open("cache/2026-12-30/_fresh.json", encoding="utf-8"))
def R(i, **k):
    r = _F[i]
    t = re.sub(r"\s+", " ", r["title"]).strip()
    j = re.sub(r"\s+", " ", r["journal"]).replace("&amp;", "&").strip()
    d = dict(pmid=r.get("pmid", "") or "", doi=r["doi"].lower(), journal=j, title=t)
    d.update(k)
    import unicodedata as _u
    for _k,_v in list(d.items()):
        if isinstance(_v,str):
            _v=_u.normalize('NFC',_v)
            for _a,_b in {'\u2082':'2','\u2085':'5','\u2010':'-','\u2019':"'",'\u2012':'-','\u03bc':'u','\u03b2':'beta','\u03b1':'alpha','\u2083':'3','\u207b':'-','\u207a':'+','\u2074':'4','\u00b2':'2','\u03ba':'kappa','\u2264':'<=','\u2265':'>=','\u0394':'Delta','\u2011':'-','\u00b3':'3','\u2080':'0','\u2081':'1','\u2084':'4'}.items(): _v=_v.replace(_a,_b)
            _v=_v.replace('\u0111','d').replace('\u0110','D')
            _v=''.join(_c if ord(_c)<0x180 or ord(_c)>0x2000 else ''.join(x for x in _u.normalize('NFKD',_c) if not _u.combining(x)) for _c in _v)
            d[_k]=_v
    return d
