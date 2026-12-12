# -*- coding: utf-8 -*-
W = "2026-12-10 -> 2026-12-10"
E = [
 dict(label="Severe COPD exacerbation,\nPM2.5 pre-pandemic", exposure="Short-term PM2.5 (increment not stated in abstract), Korean NHIS case-crossover 2010-2019, 992,814 exacerbations", est=1.015, lo=1.011, hi=1.018, metric="OR", src="Korea COPD case-crossover"),
 dict(label="Severe COPD exacerbation,\nPM2.5 pandemic period", exposure="Short-term PM2.5 (increment not stated in abstract), Korean NHIS case-crossover 2020-2022", est=0.918, lo=0.909, hi=0.927, metric="OR", src="Korea COPD case-crossover"),
 dict(label="Preterm birth,\nUFP (Iran)", exposure="Per IQR (7,767 particles/cm3) pregnancy-average UFP, 1.53 million Iranian births", est=1.112, lo=1.103, hi=1.123, metric="aOR", src="Iran national UFP-PTB cohort", inc="per IQR / SD"),
 dict(label="Very preterm birth,\nUFP (Iran)", exposure="Per IQR (7,767 particles/cm3) pregnancy-average UFP", est=1.197, lo=1.165, hi=1.230, metric="aOR", src="Iran national UFP-PTB cohort", inc="per IQR / SD"),
 dict(label="Extremely preterm birth,\nUFP (Iran)", exposure="Per IQR (7,767 particles/cm3) pregnancy-average UFP", est=1.380, lo=1.323, hi=1.439, metric="aOR", src="Iran national UFP-PTB cohort", inc="per IQR / SD"),
 dict(label="Suspected DCD,\nearly-pregnancy UFP", exposure="Per IQR (3,075 N/cm3) early-pregnancy UFP, Shanghai discovery cohort (n 2,145)", est=1.17, lo=1.02, hi=1.36, metric="aOR", src="Shanghai UFP motor outcomes", inc="per IQR / SD"),
 dict(label="Suspected DCD,\nmid-pregnancy UFP", exposure="Per IQR (3,082 N/cm3) mid-pregnancy UFP, Shanghai discovery cohort", est=1.16, lo=1.00, hi=1.35, metric="aOR", src="Shanghai UFP motor outcomes", inc="per IQR / SD"),
 dict(label="AECOPD admission,\ncumulative PM2.5 (Wanzhou)", exposure="Cumulative-lag PM2.5 (increment not stated in abstract), DLNM, Wanzhou 2018-2022", est=1.028, lo=1.008, hi=1.049, metric="RR", src="Wanzhou AECOPD time-series"),
 dict(label="Cardiovascular ED visits,\nhigh-smoke tracts (LA fires)", exposure="High vs minimal wildfire-smoke census tracts, week after 7 Jan 2025 ignition, 3.7 million KPSC members", est=4.3, lo=0.6, hi=18.6, metric="% change", src="LA fires KPSC ITS", inc="categorical contrast"),
 dict(label="Neuropsychiatric ED visits,\nhigh-smoke tracts (LA fires)", exposure="High vs minimal wildfire-smoke census tracts, week after ignition", est=7.7, lo=-1.8, hi=19.0, metric="% change", src="LA fires KPSC ITS", inc="categorical contrast"),
]
L = [
 dict(n=2, note="Iran UFP preterm;\nShanghai UFP"),
 dict(n=2, note="Shanghai preschool motor;\nUK school-gate study"),
 dict(n=0, note=""),
 dict(n=2, note="LA fires KPSC;\nMontana CHC patients"),
 dict(n=2, note="Korean COPD;\nWanzhou AECOPD"),
]
