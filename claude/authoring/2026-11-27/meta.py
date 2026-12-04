# -*- coding: utf-8 -*-
W = "2026-11-27 -> 2026-11-27"
E = [
 dict(label="Waitlist death/deterioration,\nheart candidates", exposure="Waitlist-period ZIP-level PM2.5 per 5 ug/m3 (increment per 5, not 10); cause-specific Cox, SRTR 2005-2025", est=1.14, lo=1.11, hi=1.18, metric="HR", src="US transplant waitlist"),
 dict(label="Waitlist death/deterioration,\nlung candidates", exposure="Waitlist-period ZIP-level PM2.5 per 5 ug/m3 (increment per 5, not 10); cause-specific Cox, SRTR 2005-2025", est=1.09, lo=1.04, hi=1.14, metric="HR", src="US transplant waitlist"),
 dict(label="Prolonged LOS after GI surgery,\nPM2.5 8-12 vs <8", exposure="Annual county EPA-monitor PM2.5 8-12 vs <8 ug/m3 (categorical contrast); modified Poisson, SEER-Medicare", est=1.06, lo=1.02, hi=1.11, metric="aRR", src="SEER-Medicare GI surgery", inc="categorical contrast"),
 dict(label="Prolonged LOS after GI surgery,\nPM2.5 >12 vs <8", exposure="Annual county EPA-monitor PM2.5 >12 vs <8 ug/m3 (categorical contrast); modified Poisson, SEER-Medicare", est=1.14, lo=1.07, hi=1.21, metric="aRR", src="SEER-Medicare GI surgery", inc="categorical contrast"),
 dict(label="Prevalent diabetes,\nPM2.5", exposure="Five-year TAP PM2.5 per IQR; GPS-adjusted logistic, Shaanxi RECS baseline (cross-sectional)", est=2.21, lo=2.01, hi=2.42, metric="aOR", src="Shaanxi RECS", inc="per IQR / SD"),
 dict(label="Prevalent diabetes,\nfive-constituent mixture", exposure="Simultaneous one-quartile increase in BC, OM, nitrate, ammonium, sulfate (per quartile); quantile g-computation", est=2.27, lo=2.04, hi=2.52, metric="aOR", src="Shaanxi RECS", inc="per IQR / SD"),
 dict(label="COVID vs non-COVID death\nclassification, PM2.5", exposure="Five-year modelled PM2.5 per 1 ug/m3; OR that an ME death is COVID rather than non-COVID natural (not a population risk)", est=0.63, lo=0.55, hi=0.72, metric="OR", src="Cook County ME preprint", inc="per 1 µg/m³ / unit"),
 dict(label="CRP, Justa stove\nassignment (ITT)", exposure="Assigned Justa engineered stove vs traditional stove (categorical contrast; stove reduced measured personal PM2.5); % difference", est=-7.32, lo=-18.54, hi=5.44, metric="% change", src="Justa RCT Honduras", inc="categorical contrast"),
 dict(label="IL-8, Justa stove\nassignment (ITT)", exposure="Assigned Justa engineered stove vs traditional stove (categorical contrast); % difference", est=4.50, lo=-2.27, hi=11.74, metric="% change", src="Justa RCT Honduras", inc="categorical contrast"),
 dict(label="Sitting MAP,\nparticle radioactivity", exposure="28-day moving-average particle gross beta activity per IQR (Bq/m3); mixed models, Normative Aging Study", est=1.66, lo=1.13, hi=2.18, metric="mmHg", src="Normative Aging Study", inc="per IQR / SD"),
 dict(label="Supine MAP,\nparticle radioactivity", exposure="28-day moving-average particle gross beta activity per IQR (Bq/m3)", est=1.78, lo=1.22, hi=2.35, metric="mmHg", src="Normative Aging Study", inc="per IQR / SD"),
 dict(label="Standing MAP,\nparticle radioactivity", exposure="28-day moving-average particle gross beta activity per IQR (Bq/m3)", est=1.57, lo=1.00, hi=2.14, metric="mmHg", src="Normative Aging Study", inc="per IQR / SD"),
]
L = [
 dict(n=0, note=""),
 dict(n=0, note=""),
 dict(n=0, note=""),
 dict(n=2, note="Honduran female cooks\n(Justa RCT); Chiang Mai\ngrill-shop workers"),
 dict(n=2, note="Normative Aging Study\nmen; SEER-Medicare\nGI-cancer surgery"),
]
