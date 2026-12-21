# -*- coding: utf-8 -*-
W = "2026-12-16 -> 2026-12-16"
E = [
 dict(label="Incident thyroid nodules,\nPM2.5 (UK Biobank)", exposure="Per IQR increase in annual LUR PM2.5, UK Biobank, 11-y follow-up", est=1.10, lo=1.02, hi=1.18, metric="HR", src="UK Biobank thyroid nodules", inc="per IQR / SD"),
 dict(label="Incident thyroid nodules,\nair-pollution index T3 vs T1", exposure="Highest vs lowest tertile of composite air-pollution index (NO2, NOx, PM2.5, PM2.5-10, PM10)", est=1.27, lo=1.10, hi=1.47, metric="HR", src="UK Biobank thyroid nodules", inc="categorical contrast"),
 dict(label="Stroke admissions,\ncombustion composite (Khon Kaen)", exposure="Per IQR increase in combustion-burden composite (z-score of PM2.5, CO, SO2, NO2), cumulative lag 0-7", est=1.07, lo=0.95, hi=1.20, metric="RR", src="Khon Kaen stroke time-series", inc="per IQR / SD"),
]
L = [
 dict(n=1, note="NYC prenatal exposure;\nnasal HLA methylation"),
 dict(n=3, note="NYC asthma methylation; Lanzhou\nadmissions; preschool haze"),
 dict(n=1, note="Lanzhou admissions\n(age 0-14)"),
 dict(n=1, note="Wildland firefighter\nrespirators"),
 dict(n=1, note="Bone density, osteoporosis,\nfracture meta-analysis"),
]
