# -*- coding: utf-8 -*-
W = "2026-12-01 -> 2026-12-01"
E = [
 dict(label="Adverse sleep outcomes,\nPM2.5 (meta-analysis)", exposure="Per 10 ug/m3 ambient PM2.5, pooled across 22 studies (I2 96.4%); trim-and-fill adjusted OR 1.12 (0.89-1.42)", est=1.43, lo=1.25, hi=1.64, metric="OR", src="Air pollution and sleep meta-analysis", inc="per 10 µg/m³"),
 dict(label="Mumps cases,\nPM2.5 lag 0-14", exposure="Per 10 ug/m3 PM2.5, cumulative lag 0-14 days, Lanzhou DLNM 2015-2025", est=1.380, lo=1.260, hi=1.511, metric="RR", src="Lanzhou mumps time series", inc="per 10 µg/m³"),
 dict(label="Incident CKD,\nmean PM2.5", exposure="Mean station PM2.5 over follow-up (increment not stated), 23,620 Portuguese adults, adjusted for other pollutants", est=1.15, lo=1.09, hi=1.21, metric="HR", src="IMPA-R-PT Portugal CKD"),
 dict(label="Urticaria,\ngenetic PM2.5 (MR)", exposure="Per SD genetically predicted residential PM2.5 (UK Biobank instruments), FinnGen outcome, IVW", est=1.105, lo=0.781, hi=1.565, metric="OR", src="Air pollution-urticaria MR", inc="per IQR / SD"),
 dict(label="Urticaria,\ngenetic PM2.5-10 (MR)", exposure="Per SD genetically predicted residential coarse PM, FinnGen outcome, IVW", est=1.421, lo=0.876, hi=2.305, metric="OR", src="Air pollution-urticaria MR", inc="per IQR / SD"),
 dict(label="Septal thickness,\nPM2.5", exposure="Per SD long-term PM2.5 (increment in ug/m3 not stated); % change in interventricular septal thickness in diastole, 5,035 Wuhan adults", est=1.85, lo=0.85, hi=2.86, metric="% change", src="Wuhan echocardiography study", inc="per IQR / SD"),
 dict(label="Mitral valve excursion,\nPM2.5", exposure="Per SD long-term PM2.5; % change in mitral valve excursion, 5,035 Wuhan adults", est=-3.55, lo=-5.13, hi=-1.93, metric="% change", src="Wuhan echocardiography study", inc="per IQR / SD"),
]
L = [
 dict(n=1, note="US prenatal wildfire\nPM2.5 (64.5M births)"),
 dict(n=1, note="Toddler indoor PM\nand blood pressure"),
 dict(n=1, note="Schools, Portugal\nand Angola (OP)"),
 dict(n=2, note="Jakarta roadside\nworkers; Guangxi\nmining dust"),
 dict(n=5, note="CHARLS CNS and\npost-stroke cognition;\nCLHLS depression;\nPortugal CKD;\nWuhan echo"),
]
