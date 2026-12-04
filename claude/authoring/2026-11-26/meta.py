# -*- coding: utf-8 -*-
W = "2026-11-26 -> 2026-11-26"
E = [
 dict(label="All-cause mortality,\nPM10 (Taiwan)", exposure="Per 10 ug/m3 annual kriged residential PM10, Fine-Gray model, Taiwanese adults at a stable address (n=82,579)", est=1.12, lo=1.09, hi=1.16, metric="aHR", src="Taiwan stable-address cohort", inc="per 10 µg/m³"),
 dict(label="Cerebrovascular mortality,\nPM10 (Taiwan)", exposure="Per 10 ug/m3 annual kriged residential PM10, subdistribution hazard (n=82,579; 163 deaths)", est=1.18, lo=1.05, hi=1.32, metric="aHR", src="Taiwan stable-address cohort", inc="per 10 µg/m³"),
 dict(label="Cancer mortality,\nPM10 (Taiwan)", exposure="Per 10 ug/m3 annual kriged residential PM10, subdistribution hazard (n=82,579; 1,203 deaths)", est=1.10, lo=1.05, hi=1.15, metric="aHR", src="Taiwan stable-address cohort", inc="per 10 µg/m³"),
 dict(label="Respiratory disease,\nPM/NOx mixture score", exposure="Per 1-SD air-pollution mixture score (WQS-weighted PM2.5, PM10, PMcoarse, NO2, NOx), UK Biobank (n=64,212)", est=1.06, lo=1.03, hi=1.10, metric="HR", src="UK Biobank diet sub-cohort", inc="per IQR / SD"),
 dict(label="COPD,\nPM/NOx mixture score", exposure="Per 1-SD air-pollution mixture score (WQS-weighted PM2.5, PM10, PMcoarse, NO2, NOx), UK Biobank (n=64,212)", est=1.09, lo=1.04, hi=1.15, metric="HR", src="UK Biobank diet sub-cohort", inc="per IQR / SD"),
 dict(label="Respiratory ED visits,\ndust 97.5th pct (Ica)", exposure="MERRA-2 surface dust mass at the 97.5th percentile vs province median, cumulative DLNM, Ica province, Peru", est=1.47, lo=1.23, hi=1.75, metric="RR", src="Ica dust time series", inc="categorical contrast"),
 dict(label="Respiratory ED visits,\ndust 97.5th pct (Chincha)", exposure="MERRA-2 surface dust mass at the 97.5th percentile vs province median, cumulative DLNM, Chincha province, Peru (less robust in sensitivity analyses)", est=1.39, lo=1.07, hi=1.79, metric="RR", src="Ica dust time series", inc="categorical contrast"),
 dict(label="Cardiopulmonary mortality,\nPM2.5 (Sierra Leone)", exposure="Per 10 ug/m3 daily MERRA-2 PM2.5, quasi-Poisson GAM, national time series 2016-2025 (preprint)", est=3.24, lo=0.16, hi=6.43, metric="% change", src="Sierra Leone SRS time series", inc="per 10 µg/m³"),
 dict(label="Cardiopulmonary mortality,\nPM10 (Sierra Leone)", exposure="Per 10 ug/m3 daily MERRA-2 PM10, quasi-Poisson GAM, national time series 2016-2025 (preprint)", est=1.12, lo=0.13, hi=2.11, metric="% change", src="Sierra Leone SRS time series", inc="per 10 µg/m³"),
]
L = [
 dict(n=1, note="Urumqi semen quality\n(4,448 men)"),
 dict(n=0, note=""),
 dict(n=0, note=""),
 dict(n=8, note="Taiwan & UK Biobank\ncohorts; wardens, dental\nstaff, venue workers;\ngym, lecture halls"),
 dict(n=0, note=""),
]
