# -*- coding: utf-8 -*-
W = "2026-12-15 -> 2026-12-15"
E = [
 dict(label="Asthma exacerbation,\npersonal PM1 (Cotonou)", exposure="Per 1 ug/m3 personal PM1 from sensor backpacks, 309 asthmatic children, mixed-effects logistic", est=1.15, lo=1.00, hi=1.32, metric="OR", src="Cotonou AirQali-4-AsmAfri", inc="per 1 µg/m³ / unit"),
 dict(label="Asthma exacerbation,\nHarmattan dust episode", exposure="Harmattan Saharan dust intrusion days vs other days (categorical contrast)", est=30.54, lo=1.04, hi=895.37, metric="OR", src="Cotonou AirQali-4-AsmAfri", inc="categorical contrast"),
 dict(label="Phlegm, iron-ore cleaning\nstaff vs administrative", exposure="Cleaning staff (highest iron and crystalline silica dust) vs administrative staff (categorical contrast)", est=50.56, lo=8.86, hi=288.59, metric="OR", src="Iron ore processing workers", inc="categorical contrast"),
 dict(label="Shortness of breath, iron-ore\ntechnical staff vs admin", exposure="Technical staff vs administrative staff (categorical contrast, intermediate dust)", est=11.05, lo=4.57, hi=26.69, metric="OR", src="Iron ore processing workers", inc="categorical contrast"),
 dict(label="Marginal zone lymphoma,\ngenetically proxied PM10", exposure="Genetically proxied PM10 (two-sample MR, IVW; per instrument-scaled unit), validation dataset", est=0.339, lo=0.165, hi=0.699, metric="OR", src="Haematological malignancy MR"),
 dict(label="Chronic lymphocytic leukaemia,\ngenetically proxied PM2.5", exposure="Genetically proxied PM2.5 (two-sample MR, after removing one outlier variant)", est=0.434, lo=0.227, hi=0.829, metric="OR", src="Haematological malignancy MR"),
 dict(label="Mild allergic conjunctivitis,\nannual PM10 (children)", exposure="Per 5 ug/m3 annual district PM10 (ML ensemble), Korean NHIS sample cohort age 0-18", est=1.02, lo=1.01, hi=1.02, metric="HR", src="Korean paediatric allergic conjunctivitis cohort"),
 dict(label="Severe allergic conjunctivitis,\nannual PM10 (children)", exposure="Per 5 ug/m3 annual district PM10 (ML ensemble), Korean NHIS sample cohort age 0-18", est=1.04, lo=1.03, hi=1.05, metric="HR", src="Korean paediatric allergic conjunctivitis cohort"),
 dict(label="Reproductive disease (men),\nfour-pollutant mixture", exposure="Per simultaneous one-quartile increase in NO2, NOx, PM2.5 and PM10 (quantile g-computation), UK Biobank men", est=1.034, lo=1.013, hi=1.055, metric="HR", src="UK Biobank metabolomic signatures", inc="per IQR / SD"),
 dict(label="Monthly mortality,\njoint heat + PM2.5 day", exposure="One additional day with heat above local P95 and PM2.5 above 15 ug/m3, replacing a neutral day (categorical contrast), Turkiye 81 provinces", est=1.00343, lo=1.00034, hi=1.00652, metric="RR", src="Turkiye joint heat-PM2.5 panel", inc="categorical contrast"),
 dict(label="Post-play FEV1,\nurban vs rural site", exposure="Urban site (PM2.5 74.2 ug/m3) vs rural site (22.2 ug/m3) during 30-min play (categorical contrast)", est=-0.187, lo=-0.245, hi=-0.129, metric="difference (L)", src="Iraqi children outdoor play", inc="categorical contrast"),
 dict(label="Post-play RMSSD,\nurban vs rural site", exposure="Urban site vs rural site during 30-min play (categorical contrast); heart-rate variability", est=-11.87, lo=-13.91, hi=-9.83, metric="ms", src="Iraqi children outdoor play", inc="categorical contrast"),
]
L = [
 dict(n=1, note="ADHD/ASD review\n(prenatal windows)"),
 dict(n=3, note="Cotonou asthma; Iraqi play;\nKorean conjunctivitis"),
 dict(n=2, note="Tehran adolescents;\nKorean cohort to 18"),
 dict(n=4, note="Iron ore; cannabis;\ncement OEL; IVF women"),
 dict(n=2, note="Spanish HF (50+);\nAlzheimer imaging review"),
]
