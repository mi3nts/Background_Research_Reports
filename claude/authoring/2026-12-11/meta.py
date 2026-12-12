# -*- coding: utf-8 -*-
W = "2026-12-11 -> 2026-12-11"
E = [
 dict(label="Sickle-cell VOE ED visits,\ncumulative PM2.5 (low-risk)", exposure="Per 10 ug/m3 all-source PM2.5, lag 0-3 cumulative, PHIS case-crossover, low-risk patients", est=1.08, lo=1.03, hi=1.13, metric="OR", src="PHIS sickle-cell VOE", inc="per 10 µg/m³"),
 dict(label="Sickle-cell VOE ED visits,\nwildfire PM2.5 lag 0", exposure="Per 10 ug/m3 wildfire-attributed PM2.5, same day, low-risk patients", est=1.11, lo=1.00, hi=1.23, metric="OR", src="PHIS sickle-cell VOE", inc="per 10 µg/m³"),
 dict(label="Premature ovarian insufficiency,\nPM2.5 (meta-analysis)", exposure="Per 10 ug/m3 long-term PM2.5, pooled random-effects", est=1.22, lo=1.14, hi=1.30, metric="RR", src="Female reproductive endocrine meta-analysis", inc="per 10 µg/m³"),
 dict(label="Premature ovarian insufficiency,\nPM10 (meta-analysis)", exposure="Per 10 ug/m3 long-term PM10, pooled random-effects", est=1.16, lo=1.13, hi=1.19, metric="RR", src="Female reproductive endocrine meta-analysis", inc="per 10 µg/m³"),
 dict(label="Premature ovarian insufficiency,\nsulfate (meta-analysis)", exposure="Per 1 ug/m3 PM2.5 sulfate, pooled random-effects", est=1.13, lo=1.10, hi=1.15, metric="RR", src="Female reproductive endocrine meta-analysis", inc="per 1 µg/m³ / unit"),
 dict(label="Premature ovarian insufficiency,\nammonium (meta-analysis)", exposure="Per 1 ug/m3 PM2.5 ammonium, pooled random-effects", est=1.12, lo=1.08, hi=1.15, metric="RR", src="Female reproductive endocrine meta-analysis", inc="per 1 µg/m³ / unit"),
]
L = [
 dict(n=0, note=""),
 dict(n=2, note="Sickle-cell VOE (PHIS);\nNew York ASD districts"),
 dict(n=1, note="Sickle-cell VOE\n(age 21 or younger)"),
 dict(n=2, note="POI meta-analysis;\ntunnel blasting workers"),
 dict(n=2, note="CHARLS heatwave-CVD;\nGBD age-related disease"),
]
