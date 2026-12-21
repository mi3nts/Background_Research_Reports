# -*- coding: utf-8 -*-
W = "2026-12-18 -> 2026-12-18"
E = [
 dict(label="Emergency care use,\nPM warning vs no warning", exposure="PM warning day vs non-warning day matched on observed PM2.5 (+/-5 ug/m3), Korea NHIS adults 40+", est=0.98, lo=0.97, hi=0.99, metric="RR", src="Korea PM warnings (JAMA Health Forum)", inc="categorical contrast"),
 dict(label="Preterm birth,\nPM2.5 (Foshan)", exposure="Per IQR pregnancy-average PM2.5, Foshan birth cohort", est=1.061, lo=1.020, hi=1.104, metric="OR", src="Foshan PTB components cohort", inc="per IQR / SD"),
 dict(label="Preterm birth,\nnitrate (Foshan)", exposure="Per IQR pregnancy-average PM2.5 nitrate", est=1.169, lo=1.110, hi=1.231, metric="OR", src="Foshan PTB components cohort", inc="per IQR / SD"),
 dict(label="Preterm birth,\nammonium (Foshan)", exposure="Per IQR pregnancy-average PM2.5 ammonium", est=1.157, lo=1.103, hi=1.212, metric="OR", src="Foshan PTB components cohort", inc="per IQR / SD"),
 dict(label="Preterm birth,\nsulfate (Foshan)", exposure="Per IQR pregnancy-average PM2.5 sulfate", est=1.081, lo=1.038, hi=1.125, metric="OR", src="Foshan PTB components cohort", inc="per IQR / SD"),
 dict(label="Preterm birth,\nblack carbon (Foshan)", exposure="Per IQR pregnancy-average PM2.5 black carbon", est=1.030, lo=0.997, hi=1.065, metric="OR", src="Foshan PTB components cohort", inc="per IQR / SD"),
 dict(label="OHCA, joint 90th pct PM2.5\n+ wet-bulb vs medians", exposure="PM2.5 17.7 vs 10.3 ug/m3 (lags 0-2) jointly with wet-bulb 13.1 vs 10.2 C, cumulative OR", est=1.12, lo=1.04, hi=1.20, metric="OR", src="Los Angeles OHCA case-crossover", inc="categorical contrast"),
 dict(label="Physical activity MET-min,\nPM2.5 (ATUS)", exposure="Per 1 ug/m3 same-day PM2.5, 10 Western US states", est=1.01, lo=1.00, hi=1.02, metric="RR", src="ATUS physical activity", inc="per 1 µg/m³ / unit"),
 dict(label="Active travel MET-min,\nPM2.5 (ATUS)", exposure="Per 1 ug/m3 same-day PM2.5, 10 Western US states", est=1.02, lo=1.00, hi=1.03, metric="RR", src="ATUS physical activity", inc="per 1 µg/m³ / unit"),
 dict(label="Autism spectrum disorder,\nPM2.5 (meta-analysis)", exposure="Per 5 ug/m3 prenatal/early-life PM2.5, harmonised, 9 studies (Hartung-Knapp)", est=1.16, lo=0.94, hi=1.43, metric="OR", src="ASD harmonised-increment meta-analysis"),
 dict(label="Autism spectrum disorder,\nPM10 (meta-analysis)", exposure="Per 10 ug/m3 PM10, 3 studies", est=1.13, lo=0.43, hi=2.99, metric="OR", src="ASD harmonised-increment meta-analysis", inc="per 10 µg/m³"),
 dict(label="COPD mortality,\nsolid-fuel use", exposure="Household solid-fuel use vs clean fuel (questionnaire proxy), CCDRFS cohort", est=1.33, lo=1.08, hi=1.64, metric="HR", src="China CCDRFS COPD cohort", inc="categorical contrast"),
 dict(label="Asthma ED visits,\nPM2.5 (NYC)", exposure="Daily PM2.5, increment not stated in abstract; % change in daily visits", est=1.38, lo=0.97, hi=1.78, metric="% change", src="NYC asthma ED time-series"),
]
L = [
 dict(n=2, note="Foshan preterm birth;\nASD meta-analysis"),
 dict(n=3, note="ASD (early life);\nMacedonian and Bradford schools"),
 dict(n=1, note="ATUS respondents\n(age 15 and older)"),
 dict(n=2, note="Jakarta street sweepers;\ncoal-dust asthma"),
 dict(n=2, note="TIGER cognition;\nEinstein Aging wearables"),
]
