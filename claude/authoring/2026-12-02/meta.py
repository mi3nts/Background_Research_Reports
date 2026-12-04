# -*- coding: utf-8 -*-
W = "2026-12-02 -> 2026-12-02"
E = [
 dict(label="CABG morbidity,\nPM2.5 Q4 vs Q1", exposure="Highest vs lowest quartile of pre-operative mean PM2.5, Chiang Mai elective isolated CABG (n=907)", est=2.06, lo=1.03, hi=4.11, metric="OR", src="Chiang Mai CABG cohort", inc="categorical contrast"),
 dict(label="CABG morbidity,\nper 10 ug/m3", exposure="Per 10 ug/m3 pre-operative mean PM2.5, continuous term", est=1.05, lo=0.97, hi=1.14, metric="OR", src="Chiang Mai CABG cohort", inc="per 10 µg/m³"),
 dict(label="CABG morbidity, per 10\n(within month-year)", exposure="Per 10 ug/m3 pre-operative PM2.5, comparisons within the same calendar month and year", est=1.24, lo=1.07, hi=1.45, metric="OR", src="Chiang Mai CABG cohort", inc="per 10 µg/m³"),
 dict(label="Twin preterm birth,\nPM2.5 per IQR", exposure="Per IQR (not stated) pregnancy PM2.5, Yunnan twins (1,199 pairs)", est=1.81, lo=1.38, hi=2.36, metric="OR", src="Yunnan twin cohort", inc="per IQR / SD"),
 dict(label="Twin low birth weight,\nPM2.5 per IQR", exposure="Per IQR (not stated) pregnancy PM2.5, Yunnan twins", est=1.25, lo=1.07, hi=1.46, metric="OR", src="Yunnan twin cohort", inc="per IQR / SD"),
 dict(label="Twin LBW preterm,\nPM2.5 per IQR", exposure="Per IQR (not stated) pregnancy PM2.5, Yunnan twins", est=1.67, lo=1.49, hi=2.03, metric="OR", src="Yunnan twin cohort", inc="per IQR / SD"),
 dict(label="Influenza, PM2.5\nlag 0", exposure="Per 100 ug/m3 daily station PM2.5 on the day of diagnosis, 13 Xinjiang cities (32,407 cases)", est=1.051, lo=1.025, hi=1.077, metric="OR", src="Xinjiang influenza case-crossover"),
 dict(label="Influenza, PM2.5\nlag 0-3", exposure="Per 100 ug/m3 PM2.5, 4-day moving average (lag 0-3)", est=1.067, lo=1.032, hi=1.103, metric="OR", src="Xinjiang influenza case-crossover"),
]
L = [
 dict(n=2, note="Yunnan twins PTB/LBW;\nChongqing gestational\nhypothyroidism"),
 dict(n=0, note=""),
 dict(n=2, note="Xinjiang influenza\n(children 0-14);\nManchester wildfire"),
 dict(n=2, note="Wood-dust workers;\ncannabis-lounge\nstaff"),
 dict(n=2, note="CABG patients;\nIndian >=50 biomarker\nprotocol"),
]
