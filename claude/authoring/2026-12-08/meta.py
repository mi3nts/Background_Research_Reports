# -*- coding: utf-8 -*-
W = "2026-12-08 -> 2026-12-08"
E = [
 dict(label="CVD, PM2.5\n(CHARLS CKM 0-3)", exposure="Per 10 µg/m³ long-term PM2.5, CHARLS adults with CKM stages 0-3 (7,466; 1,720 events)", est=1.05, lo=1.02, hi=1.08, metric="HR", src="CHARLS CKM PM-CVD cohort", inc="per 10 µg/m³"),
 dict(label="CVD, PM1\n(CHARLS CKM 0-3)", exposure="Per 10 µg/m³ long-term PM1, CHARLS CKM cohort", est=1.06, lo=1.01, hi=1.12, metric="HR", src="CHARLS CKM PM-CVD cohort", inc="per 10 µg/m³"),
 dict(label="CVD, PM10\n(CHARLS CKM 0-3)", exposure="Per 10 µg/m³ long-term PM10, CHARLS CKM cohort", est=1.05, lo=1.04, hi=1.07, metric="HR", src="CHARLS CKM PM-CVD cohort", inc="per 10 µg/m³"),
 dict(label="CV morbidity, PM2.5\n(Europe meta-analysis)", exposure="Per 10 µg/m³ PM2.5, pooled European studies 2020-2026", est=1.23, lo=1.08, hi=1.39, metric="RR", src="European cardiorespiratory meta-analysis", inc="per 10 µg/m³"),
 dict(label="CV morbidity, PM10\n(Europe meta-analysis)", exposure="Per 10 µg/m³ PM10, pooled European studies 2020-2026", est=1.14, lo=1.01, hi=1.29, metric="RR", src="European cardiorespiratory meta-analysis", inc="per 10 µg/m³"),
 dict(label="Resp. morbidity, PM2.5\n(Europe meta-analysis)", exposure="Per 10 µg/m³ PM2.5, pooled European studies 2020-2026", est=1.13, lo=0.99, hi=1.29, metric="RR", src="European cardiorespiratory meta-analysis", inc="per 10 µg/m³"),
 dict(label="Resp. morbidity, PM10\n(Europe meta-analysis)", exposure="Per 10 µg/m³ PM10, pooled European studies 2020-2026", est=1.04, lo=1.01, hi=1.08, metric="RR", src="European cardiorespiratory meta-analysis", inc="per 10 µg/m³"),
 dict(label="Oral/pharynx cancer\nincidence, PM2.5", exposure="Per 10 µg/m³ PM2.5, pooled lip/oral cavity/pharynx cancer incidence", est=1.05, lo=0.98, hi=1.12, metric="RR", src="Head and neck cancer meta-analysis", inc="per 10 µg/m³"),
 dict(label="Head & neck cancer\nmortality, PM2.5 3+ y", exposure="Per 10 µg/m³ PM2.5 averaged over 3 or more years, pooled HNC mortality", est=1.16, lo=1.01, hi=1.32, metric="RR", src="Head and neck cancer meta-analysis", inc="per 10 µg/m³"),
 dict(label="Circulatory ambulance calls,\ncold wave + PM2.5 overlap", exposure="Overlapping cold-wave and PM2.5 episode vs neither (categorical contrast, P2T2 definition), cumulative lag 0-21, Shijiazhuang", est=1.150, lo=1.015, hi=1.302, metric="RR", src="Shijiazhuang compound exposure time-series", inc="categorical contrast"),
 dict(label="Telomere length,\nbreathing-zone PM1", exposure="Per 1 µg/m³ higher breathing-zone PM1 (higher-exposure stratum), e-waste workers and reference, Accra (n=60)", est=-0.0020, lo=-0.0037, hi=-0.0002, metric="beta", src="Agbogbloshie telomere study", inc="per 1 µg/m³ / unit"),
]
L = [
 dict(n=1, note="PCOS review incl.\nprenatal PM2.5"),
 dict(n=1, note="Wildfire smoke and\nchildren (parents)"),
 dict(n=0, note=""),
 dict(n=2, note="Accra e-waste workers;\nCHARLS adults 45+"),
 dict(n=1, note="US nursing-facility\nresidents"),
]
