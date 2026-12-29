# -*- coding: utf-8 -*-
W = "2026-12-23 -> 2026-12-23"
E = [
 dict(label="Next-year mortality,\nPM2.5 (Medicare)", exposure="Per 10 ug/m3 annual PM2.5; 55.1 M Medicare FFS beneficiaries 2001-2018", est=1.079, lo=1.077, hi=1.082, metric="OR", src="Medicare chronic-condition subgroups (Environ Int)", inc="per 10 µg/m³"),
 dict(label="Mortality, AMI\nsubgroup (Medicare)", exposure="Per 10 ug/m3 annual PM2.5; acute MI chronic-condition subgroup", est=1.136, lo=1.114, hi=1.158, metric="OR", src="Medicare chronic-condition subgroups (Environ Int)", inc="per 10 µg/m³"),
 dict(label="Mortality, asthma\nsubgroup (Medicare)", exposure="Per 10 ug/m3 annual PM2.5; asthma chronic-condition subgroup", est=1.101, lo=1.089, hi=1.112, metric="OR", src="Medicare chronic-condition subgroups (Environ Int)", inc="per 10 µg/m³"),
 dict(label="Impaired glycemia\npostpartum (MADRES)", exposure="Per IQR (1.70 ug/m3) pregnancy-average IDW PM2.5; HbA1c >=5.7% over 6 y postpartum", est=2.41, lo=1.28, hi=4.50, metric="OR", src="MADRES postpartum biomarkers (Environ Res)", inc="per IQR / SD"),
 dict(label="NEC, gestational\nPM2.5 (preprint)", exposure="Per 1 ug/m3 (per unit) satellite-derived gestational PM2.5; 104 cases / 208 controls", est=1.10, lo=1.011, hi=1.197, metric="OR", src="Guangzhou NEC case-control (preprint)", inc="per 1 µg/m³ / unit"),
 dict(label="NEC, gestational\nBC (preprint)", exposure="Per 1 ug/m3 (per unit) satellite-derived gestational black carbon", est=4.70, lo=1.089, hi=20.312, metric="OR", src="Guangzhou NEC case-control (preprint)", inc="per 1 µg/m³ / unit"),
]
L = [
 dict(n=1, note="Guangzhou neonates\n(NEC case-control)"),
 dict(n=2, note="Children with AML;\nKo-CHENS 2-3 y"),
 dict(n=0, note=""),
 dict(n=2, note="MADRES postpartum\nwomen; HPV-tested women"),
 dict(n=2, note="Medicare >=65 y\n(AD PAF; mortality)"),
]
