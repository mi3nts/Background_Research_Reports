# -*- coding: utf-8 -*-
W = "2026-12-14 -> 2026-12-14"
E = [
 dict(label="Neonatal asphyxia,\nPM2.5 14-day window", exposure="Per IQR increase in PM2.5 over the 14 days before delivery (IQR not given), Shandong birth cohort", est=1.16, lo=1.09, hi=1.24, metric="OR", src="Shandong neonatal asphyxia cohort", inc="per IQR / SD"),
 dict(label="Neonatal asphyxia,\npollutant mixture (WQS)", exposure="Per quantile increase in the PM2.5-NO2-CO mixture, WQS, 14-day window", est=1.09, lo=1.02, hi=1.17, metric="OR", src="Shandong neonatal asphyxia cohort", inc="per IQR / SD"),
 dict(label="Schizophrenia spectrum,\ncomposite pollution score", exposure="Per unit of composite air-pollution exposure score (PM2.5, PMcoarse, PM10, NO2, NOx); unit scaling not given in abstract", est=1.242, lo=1.171, hi=1.317, metric="HR", src="SSD lifestyle-PRS cohort"),
 dict(label="Schizophrenia spectrum,\nhigh pollution + high PRS", exposure="High pollution score and high polygenic risk vs low pollution and low genetic risk (categorical contrast)", est=3.615, lo=2.607, hi=5.013, metric="HR", src="SSD lifestyle-PRS cohort", inc="categorical contrast"),
 dict(label="9th-grade GPA,\nPM2.5 (low adversity)", exposure="Per 5 ug/m3 15-year residential PM2.5, low-adversity trajectory group, DANLIFE", est=-0.81, lo=-0.87, hi=-0.74, metric="GPA points", src="DANLIFE school achievement"),
 dict(label="9th-grade GPA,\nPM2.5 (high adversity)", exposure="Per 5 ug/m3 15-year residential PM2.5, high-adversity trajectory group, DANLIFE", est=-0.36, lo=-0.47, hi=-0.24, metric="GPA points", src="DANLIFE school achievement"),
]
L = [
 dict(n=2, note="Neonatal asphyxia (Shandong);\nwildfire smoke in pregnancy"),
 dict(n=2, note="DANLIFE childhood exposure;\nED asthma (age 4-18)"),
 dict(n=2, note="DANLIFE 9th-grade GPA;\nED asthma adolescents"),
 dict(n=3, note="PWH vitamin D RCT; SSD cohort;\nUttar Pradesh women"),
 dict(n=0, note=""),
]
