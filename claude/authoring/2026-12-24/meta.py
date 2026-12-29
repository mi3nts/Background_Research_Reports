# -*- coding: utf-8 -*-
W = "2026-12-24 -> 2026-12-24"
E = [
 dict(label="CVD inpatient,\nsandstorm day", exposure="Sandstorm process day vs non-sandstorm day, lag 0; adjusted for PM2.5, NO2, O3 (Shizuishan, preprint)", est=1.273, lo=1.137, hi=1.426, metric="RR", src="Shizuishan sandstorm case-crossover (Research Square)", inc="categorical contrast"),
 dict(label="Equine BAL inflammation,\nPM2.5", exposure="Per 1 ug/m3 PM2.5 on BAL sampling day, station within 100 km; 105 horses, ordinal regression", est=1.03, lo=1.00, hi=1.07, metric="OR", src="Western Canada horse AQHI study (J Vet Intern Med)", inc="per 1 µg/m³ / unit"),
 dict(label="CCVD, T34DMPP\nin PM2.5", exposure="Per IQR organophosphate ester T34DMPP in PM2.5, 105 school sites; cluster-robust CI (unclustered 1.143-1.182)", est=1.163, lo=0.960, hi=1.409, metric="OR", src="PRD OPE ecological cross-section (Toxics)", inc="per IQR / SD"),
]
L = [
 dict(n=0, note=""),
 dict(n=0, note=""),
 dict(n=0, note=""),
 dict(n=3, note="UKB adults; PRD adult\nfamily members;\nCVD hospital visits"),
 dict(n=0, note=""),
]
