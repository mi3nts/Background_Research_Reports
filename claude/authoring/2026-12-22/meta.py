# -*- coding: utf-8 -*-
W = "2026-12-22 -> 2026-12-22"
E = [
 dict(label="Type 2 diabetes,\nPM2.5 (umbrella)", exposure="Per 10 ug/m3 ambient PM2.5, summary risk ratio from selected meta-analysis (n=15 studies; moderate GRADE)", est=1.09, lo=1.02, hi=1.17, metric="RR", src="Climate/environment and diabetes umbrella review (Diabetologia)", inc="per 10 µg/m³"),
 dict(label="Incident heart disease,\nPM2.5 (2 CN cohorts)", exposure="Per 1 ug/m3 long-term residential PM2.5, single-exposure Cox; 42,526 adults >=45 y", est=1.014, lo=1.011, hi=1.016, metric="HR", src="Pooled Chinese cohorts, pollutants and climate risk (Eur J Prev Cardiol)", inc="per 1 µg/m³ / unit"),
 dict(label="Heart failure,\nPM2.5 (343k cohort)", exposure="Per 1 ug/m3 baseline annual residential PM2.5; 13.7-y follow-up", est=1.034, lo=1.009, hi=1.059, metric="HR", src="PM2.5, green space and HF cohort (BMC Public Health)", inc="per 1 µg/m³ / unit"),
 dict(label="Dementia, women,\nPM2.5 (ASPREE)", exposure="Per 1 ug/m3 1-year pre-baseline PM2.5, women aged >70 (conference abstract)", est=1.07, lo=1.01, hi=1.14, metric="HR", src="ASPREE sex-specific PM2.5 and dementia (Alzheimer's Dement abstract)", inc="per 1 µg/m³ / unit"),
 dict(label="Dementia, all,\nPM2.5 >10 vs <5", exposure="PM2.5 >10 vs <5 ug/m3, ASPREE overall (conference abstract)", est=1.50, lo=0.97, hi=2.31, metric="HR", src="ASPREE sex-specific PM2.5 and dementia (Alzheimer's Dement abstract)", inc="categorical contrast"),
 dict(label="All-cancer incidence,\nPM2.5 Q4 vs Q1", exposure="Highest vs lowest quartile of 2016-2020 county CACES PM2.5 (median 6.7 ug/m3), SVI-adjusted; ecological", est=1.07, lo=1.05, hi=1.08, metric="aRR", src="US county PM2.5, SVI and cancer (BMC Public Health)", inc="categorical contrast"),
 dict(label="Lung cancer incidence,\nPM2.5 Q4 vs Q1", exposure="Highest vs lowest quartile of county CACES PM2.5, SVI-adjusted; ecological", est=1.07, lo=1.03, hi=1.10, metric="aRR", src="US county PM2.5, SVI and cancer (BMC Public Health)", inc="categorical contrast"),
 dict(label="Child sleep disorder,\nPM2.5-PAH mixture", exposure="Per one-unit (quantile) increase in WQS index of 18 PM2.5-bound PAHs measured at schools; 131,370 children", est=2.13, lo=2.03, hi=2.23, metric="OR", src="PRD PM2.5-PAHs and child sleep (Toxics)", inc="per IQR / SD"),
 dict(label="Breathlessness,\nhigh PM2.5 (night market)", exposure="Elevated vs non-elevated DustTrak PM2.5 among 60 night-market workers", est=2.20, lo=0.248, hi=19.527, metric="PR", src="Selangor night-market workers (Asian J Atmos Environ)", inc="categorical contrast"),
 dict(label="Memory decline, WUI PM0.1\n(STAR)", exposure="Per IQR 5-year wildland-urban-interface PM0.1 (CTM); additional SD/year change in verbal episodic memory; IQR not stated", est=-0.06, lo=-0.11, hi=-0.01, metric="beta", src="KHANDLE/STAR wildfire UFP and cognition (Alzheimer's Dement abstract)", inc="per IQR / SD"),
 dict(label="Memory decline, WUI PM0.1\n(KHANDLE)", exposure="Per IQR 5-year WUI PM0.1 (CTM); additional SD/year change in verbal episodic memory", est=-0.03, lo=-0.05, hi=-0.01, metric="beta", src="KHANDLE/STAR wildfire UFP and cognition (Alzheimer's Dement abstract)", inc="per IQR / SD"),
]
L = [
 dict(n=2, note="Korean births (PTB/LBW);\nmale fertility review"),
 dict(n=1, note="Children 6-18 y\n(PRD sleep)"),
 dict(n=0, note=""),
 dict(n=8, note="Adults: CN cohorts, HF cohort,\ndiabetes, workers (TBM,\nnight market), Whitehall II"),
 dict(n=6, note="Older adults: Asturias\nadmissions, ASPREE, HRS,\nKHANDLE/STAR, SLaM"),
]
