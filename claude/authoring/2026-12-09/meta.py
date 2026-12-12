# -*- coding: utf-8 -*-
W = "2026-12-09 -> 2026-12-09"
E = [
 dict(label="Active adult asthma,\nPM2.5/NO2/O3 mixture", exposure="Per joint one-quartile increase in nine modelled PM2.5, NO2 and O3 exposure-timepoint components (1990, 2000, 2010), quantile g-computation, RHINE (5,299 adults)", est=2.24, lo=1.33, hi=3.78, metric="aOR", src="RHINE qgcomp asthma", inc="per IQR / SD"),
 dict(label="Ischemic placental disease,\nbrake-wear barium", exposure="Per IQR first-trimester PM2.5-bound barium (brake-wear tracer; model from filters, low-cost PM2.5 network and land use), 178 UCLA pregnancies", est=1.7, lo=1.1, hi=2.7, metric="aOR", src="UCLA ischemic placental disease", inc="per IQR / SD"),
 dict(label="Ischemic placental disease,\ntire-wear zinc", exposure="Per IQR first-trimester PM2.5-bound zinc (tire-wear tracer), same model, 178 UCLA pregnancies", est=1.4, lo=0.86, hi=2.4, metric="aOR", src="UCLA ischemic placental disease", inc="per IQR / SD"),
 dict(label="CBCL total problems,\nprenatal PM2.5 (preschool)", exposure="Prenatal PM2.5 (LUR), increment not stated in the abstract, 489 Tarragona preschoolers", est=2.25, lo=1.52, hi=3.38, metric="aOR", src="Tarragona cohorts CBCL"),
 dict(label="CBCL total problems,\npostnatal PM2.5 (preschool)", exposure="Postnatal PM2.5 (LUR), increment not stated in the abstract, 489 Tarragona preschoolers", est=4.69, lo=2.38, hi=9.59, metric="aOR", src="Tarragona cohorts CBCL"),
 dict(label="Chronic rhinosinusitis,\n<=400 m from interstate", exposure="Residence within 400 m of an interstate highway vs not (categorical contrast, traffic proxy), 6,523 matched pairs", est=1.216, lo=1.061, hi=1.394, metric="aOR", src="Johns Hopkins CRS case-control", inc="categorical contrast"),
 dict(label="FEV1/FVC (%), all three\npollutants high (CLSA)", exposure="High PM2.5, NO2 and O3 group vs low NO2/low O3 reference (decision-tree groups; categorical contrast), 21,339 CLSA adults", est=-2.813, lo=-3.846, hi=-1.779, metric="difference (%)", src="CLSA multi-pollutant lung function", inc="categorical contrast"),
 dict(label="FVC (L), high O3 +\nhigh PM2.5 (CLSA)", exposure="High O3 and high PM2.5 group vs low NO2/low O3 reference (categorical contrast), 21,339 CLSA adults", est=-0.095, lo=-0.118, hi=-0.069, metric="difference (L)", src="CLSA multi-pollutant lung function", inc="categorical contrast"),
]
L = [
 dict(n=3, note="UCLA placental disease;\nTarragona prenatal; Alaska smoke"),
 dict(n=3, note="Tarragona children; Beijing\npanel; paediatric asthma review"),
 dict(n=0, note="none"),
 dict(n=2, note="RHINE adult asthma;\nCRS case-control"),
 dict(n=2, note="CLSA 45-85;\nGBD IHD 55+"),
]
