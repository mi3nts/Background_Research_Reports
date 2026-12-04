# -*- coding: utf-8 -*-
# Bibliographic fields copied from the harvest cache only (no hand-written DOIs).
import json, re
_F = json.load(open("cache/2026-11-30/_fresh.json", encoding="utf-8"))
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
            for _a,_b in {'\u2082':'2','\u2085':'5','\u2010':'-','\u2019':"'",'\u2012':'-','\u0394':'Delta ','\u03b4':'delta ','\u00b7':'.','\u2212':'-','\u00ba':'deg','\u00b0':' deg ','\u03ba':'kappa ','\u03bc':'u','\u00b3':'3','\u2075':'5','\u2081':'1','\u2080':'0','\u207b':'-','\u2264':'<=','\u2265':'>=','\u00d7':'x','\u2013':'-','\u2014':'-','\u201c':'"','\u201d':'"','\u2018':"'",'\u015e':'S','\u015f':'s','\u00dc':'U','\u00fc':'u','\u0130':'I','\u0131':'i','\u011e':'G','\u011f':'g'}.items(): _v=_v.replace(_a,_b)
            d[_k]=_v
    return d
