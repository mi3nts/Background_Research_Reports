# -*- coding: utf-8 -*-
W = "2026-12-06 -> 2026-12-06"
E = [
 dict(label="Infant amoxicillin,\nprenatal PM2.5 (aOR)", exposure="Per IQR prenatal PM2.5 (annual means at delivery postcode, weighted by pregnancy months), any first-year dispensing, 524,710 Scottish births (preprint)", est=1.13, lo=1.12, hi=1.14, metric="aOR", src="Scotland prenatal PM2.5-antibiotics", inc="per IQR / SD"),
 dict(label="Infant phenoxymethylpenicillin,\nprenatal PM2.5 (aOR)", exposure="Per IQR prenatal PM2.5, any first-year dispensing, Scottish births (preprint)", est=1.17, lo=1.13, hi=1.21, metric="aOR", src="Scotland prenatal PM2.5-antibiotics", inc="per IQR / SD"),
 dict(label="Infant amoxicillin,\nprenatal PM2.5 (aIRR)", exposure="Per IQR prenatal PM2.5, count of first-year dispensings, Scottish births (preprint)", est=1.11, lo=1.10, hi=1.12, metric="IRR", src="Scotland prenatal PM2.5-antibiotics", inc="per IQR / SD"),
 dict(label="Incident COPD,\nnitrate Q4 vs Q1", exposure="Highest vs lowest quartile of modelled PM2.5 nitrate (deep forest), Yinzhou cohort, 30,108 adults", est=1.33, lo=1.07, hi=1.65, metric="HR", src="Yinzhou LAN-COPD cohort", inc="categorical contrast"),
 dict(label="TNBC vs other subtypes,\nPM2.5 (case-only)", exposure="Per 5 ug/m3 tract PM2.5, 5-year lag, Georgia Cancer Registry case-only (43,142 cases)", est=1.11, lo=1.02, hi=1.21, metric="OR", src="Georgia breast cancer subtypes"),
 dict(label="Post-surgical outcome,\nlung cancer (pooled PM2.5)", exposure="Pooled PM2.5 HR across studies with unharmonised increments, meta-analysis of 5 studies", est=1.031, lo=1.016, hi=1.047, metric="HR", src="Lung cancer surgery meta-analysis"),
]
L = [
 dict(n=1, note="Scottish births,\nprenatal PM2.5"),
 dict(n=2, note="Scotland infant\nantibiotics; MENA asthma"),
 dict(n=0, note=""),
 dict(n=3, note="Yinzhou COPD; Georgia\nbreast cancer; lung surgery"),
 dict(n=0, note=""),
]
