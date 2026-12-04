# -*- coding: utf-8 -*-
W = "2026-12-03 -> 2026-12-03"
E = [
 dict(label="Breast cancer,\nwildfire PM2.5 3-y mean", exposure="Per IQR (0.24 ug/m3) 3-year rolling mean wildfire-specific PM2.5, ML fusion model, Sister Study (48,351 women)", est=1.03, lo=1.01, hi=1.06, metric="HR", src="Sister Study wildfire-breast cancer", inc="per IQR / SD"),
 dict(label="Breast cancer,\nsmoke days", exposure="Per 21 additional wildfire smoke days (days >0 ug/m3 wildfire PM2.5), Sister Study", est=1.08, lo=1.03, hi=1.14, metric="HR", src="Sister Study wildfire-breast cancer"),
 dict(label="Breast cancer, smoke days\n(never-smokers)", exposure="Per 21 additional smoke days among never-smokers, Sister Study", est=1.17, lo=1.09, hi=1.26, metric="HR", src="Sister Study wildfire-breast cancer"),
 dict(label="Childhood asthma,\nPM10 (Sarajevo)", exposure="Per 10 ug/m3 study-period mean PM10 (municipality level, 8 stations), 1,800 children", est=1.47, lo=1.15, hi=1.88, metric="aOR", src="Sarajevo Canton cross-sectional", inc="per 10 µg/m³"),
 dict(label="Asthma admission,\nPM2.5 on pine-pollen days", exposure="PM2.5 35 vs 5 ug/m3 on pine-pollen days (categorical contrast, DLNM), 15 Korean provinces", est=1.126, lo=1.028, hi=1.232, metric="RR", src="Korea pollen x PM2.5 time-series", inc="categorical contrast"),
 dict(label="FVC z-score, highest\nvs lowest PM2.5 trajectory", exposure="Highest vs lowest life-course PM2.5 trajectory (LUR from birth), pre-BD FVC at 25.7 y, PIAMA", est=-0.335, lo=-0.575, hi=-0.096, metric="z-score", src="PIAMA lung function", inc="categorical contrast"),
 dict(label="FEV1 z-score, highest\nvs lowest PM2.5 trajectory", exposure="Highest vs lowest life-course PM2.5 trajectory, pre-BD FEV1 at 25.7 y, PIAMA", est=-0.260, lo=-0.513, hi=-0.007, metric="z-score", src="PIAMA lung function", inc="categorical contrast"),
 dict(label="Visual memory,\nPM2.5 component mixture", exposure="Per quintile of the midlife PM2.5 component mixture (WQS), RCFT immediate recall 10 y later, Emory Healthy Brain Study (preprint)", est=-0.06, lo=-0.09, hi=-0.04, metric="beta (WQS)", src="Emory Healthy Brain Study"),
]
L = [
 dict(n=2, note="ECHO fetal growth;\nprenatal rat kidney"),
 dict(n=2, note="Sarajevo children;\nPIAMA from birth"),
 dict(n=1, note="PIAMA peak lung\nfunction at 25.7 y"),
 dict(n=2, note="Sister Study;\nLondon commuters"),
 dict(n=1, note="Emory cognition\n10 y after midlife"),
]
