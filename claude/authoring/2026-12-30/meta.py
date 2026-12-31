# -*- coding: utf-8 -*-
W = "2026-12-30 -> 2026-12-30"
E = [
 dict(label="Daily stroke, PM2.5\nat cold (P5) temp", exposure="PM2.5 per IQR (49 µg/m³), lag 0-7, at 5th-percentile temperature; Heze 2014-2025", est=1.126, lo=1.078, hi=1.177, metric="RR", src="Heze time-series (Front Public Health)", inc="per IQR / SD"),
 dict(label="Daily stroke, joint\ncold + high PM2.5", exposure="Joint extreme cold (P5) and high PM2.5 (P90, 112.65 µg/m³) vs neither (categorical contrast); Heze", est=1.258, lo=1.179, hi=1.342, metric="RR", src="Heze time-series (Front Public Health)", inc="categorical contrast"),
 dict(label="Live-birth conceptions,\nPM2.5 wk 6-21 (Spain)", exposure="PM2.5 per 10 µg/m³ in gestational weeks 6-21; LBIC counts (lower = more loss); Spain 2003-2017", est=0.92, lo=0.87, hi=0.96, metric="RR", src="Spain LBIC time-series (Environ Epidemiol)", inc="per 10 µg/m³"),
 dict(label="Overall pain, AQI\n(CHARLS cancer)", exposure="Residential AQI, increment not stated in abstract (per 1 unit assumed); CHARLS arthritis-free cancer cohort", est=1.008, lo=0.896, hi=1.135, metric="OR", src="CHARLS cancer pain (J Vis Exp)", inc="per 1 µg/m³ / unit"),
 dict(label="CVD mortality, wildfire\nPM2.5 (US counties)", exposure="Wildfire PM2.5 per 10 µg/m³, cumulative months 1-3, at SVI 0; 3,100 US counties 2006-2023 (preprint)", est=1.058, lo=1.033, hi=1.084, metric="RR", src="Wildfire CVD lag preprint (Research Square)", inc="per 10 µg/m³"),
 dict(label="Child all-cause admission,\nfire PM2.5, low tree cover", exposure="Landscape-fire PM2.5 per 10 µg/m³, communities with low tree cover (RR from +1.4%); 1,012 communities, 7 countries", est=1.014, lo=1.012, hi=1.016, metric="RR", src="Multi-country paediatric (Nat Commun)", inc="per 10 µg/m³"),
 dict(label="Child all-cause admission,\nfire PM2.5, high tree cover", exposure="Landscape-fire PM2.5 per 10 µg/m³, communities with high tree cover (RR from +0.5%)", est=1.005, lo=1.002, hi=1.008, metric="RR", src="Multi-country paediatric (Nat Commun)", inc="per 10 µg/m³"),
 dict(label="Bladder cancer, traffic\naxis, 5-y lag (UKB)", exposure="Traffic/combustion mixture axis per SD, 5-year lag subset; UK Biobank", est=1.142, lo=1.047, hi=1.247, metric="HR", src="UK Biobank (Environ Sci Eur)", inc="per IQR / SD"),
]
L = [
 dict(n=2, note="Spain conceptions;\nprenatal brain SR"),
 dict(n=2, note="Paediatric fire\nadmissions 0-19; SR"),
 dict(n=0, note=""),
 dict(n=2, note="Woodworkers (Jimma);\nUK Biobank 40-69"),
 dict(n=1, note="CHARLS cancer\npatients 45+"),
]
