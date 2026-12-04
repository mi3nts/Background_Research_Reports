# -*- coding: utf-8 -*-
W = "2026-11-30 -> 2026-11-30"
E = [
 dict(label="hs-cTnI,\nPM2.5 lag 0-5 y", exposure="Per 5 ug/m3 modelled residential PM2.5, 0-5 year lag window; % higher high-sensitivity cardiac troponin I, Whitehall II (7,240 adults)", est=5.6, lo=0.2, hi=11.4, metric="% change", src="Whitehall II troponin cohort"),
 dict(label="hs-cTnI,\nPM10 lag 0-5 y", exposure="Per 5 ug/m3 modelled residential PM10, 0-5 year lag window; % higher cardiac troponin I, Whitehall II", est=5.7, lo=1.7, hi=9.9, metric="% change", src="Whitehall II troponin cohort"),
 dict(label="AIDS-related mortality,\nPM2.5 lag 0-10 d", exposure="Per interquartile-range increase in gridded daily PM2.5, cumulative lag 0-10 days; 1,075 AIDS-related deaths, Liuzhou case-crossover", est=1.58, lo=1.22, hi=2.05, metric="OR", src="Liuzhou AIDS mortality case-crossover", inc="per IQR / SD"),
 dict(label="Vulvovaginal candidiasis,\nPM2.5 trimester 1", exposure="Per 10 ug/m3 first-trimester PM2.5 (10 km grid), Firth logistic; 845 pregnancies, Tianjin. Not significant after FDR correction", est=1.29, lo=1.06, hi=1.58, metric="OR", src="Tianjin pregnancy cohort", inc="per 10 µg/m³"),
 dict(label="Birthweight, PM2.5\ntrimester 1 (Black mothers)", exposure="Per 1 ug/m3 county-level 24-h PM2.5 in trimester 1; grams of birthweight, 756,973 Maryland births", est=-3.0, lo=-4.2, hi=-1.8, metric="g", src="Maryland birth cohort", inc="per 1 µg/m³ / unit"),
 dict(label="Birthweight, PM2.5\ntrimester 1 (non-Black)", exposure="Per 1 ug/m3 county-level 24-h PM2.5 in trimester 1; grams of birthweight, Maryland", est=-1.9, lo=-2.8, hi=-1.0, metric="g", src="Maryland birth cohort", inc="per 1 µg/m³ / unit"),
 dict(label="Osteoporosis,\n5-year AQI per IQR", exposure="Per IQR of five-year AQI interpolated from nine monitors; prevalence ratio, 1,033 Nanjing health-check adults", est=1.86, lo=1.63, hi=2.14, metric="PR", src="Nanjing osteoporosis cross-section", inc="per IQR / SD"),
 dict(label="Severe chewing inability,\ndouble household smoke", exposure="Household biomass cooking plus passive tobacco smoke vs neither (categorical contrast); never-smoking women, CHARLS prospective", est=1.83, lo=1.22, hi=2.73, metric="RR", src="CHARLS oral function cohort", inc="categorical contrast"),
 dict(label="Severe chewing inability,\npersistent clean fuel", exposure="Persistent clean cooking fuel vs persistent biomass (categorical contrast), IPW transition model; CHARLS never-smoking women", est=0.61, lo=0.47, hi=0.80, metric="RR", src="CHARLS oral function cohort", inc="categorical contrast"),
]
L = [
 dict(n=3, note="Tianjin vaginal\nmicroecology; Maryland\nbirthweight; Nanning\nsibling design"),
 dict(n=1, note="Wildfire-smoke\nprotection, new\nmothers"),
 dict(n=1, note="Chiang Rai\nschool dust"),
 dict(n=5, note="Whitehall II; Liuzhou;\nBangkok drivers; Turkish\nforestry; gym bioaerosol"),
 dict(n=2, note="Nanjing osteoporosis;\nCHARLS/LASI oral\nfunction"),
]
