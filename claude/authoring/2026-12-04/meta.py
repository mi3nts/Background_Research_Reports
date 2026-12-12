# -*- coding: utf-8 -*-
W = "2026-12-04 -> 2026-12-04"
E = [
 dict(label="Squamous lung cancer,\nPM2.5 sulfate", exposure="Per IQR residential PM2.5 sulfate (2000-2004, spatiotemporal model), NIH-AARP (364,842)", est=1.15, lo=1.04, hi=1.27, metric="HR", src="NIH-AARP PM2.5 components-lung cancer", inc="per IQR / SD"),
 dict(label="Squamous lung cancer,\nblack carbon", exposure="Per IQR residential black carbon, NIH-AARP", est=1.09, lo=1.01, hi=1.17, metric="HR", src="NIH-AARP PM2.5 components-lung cancer", inc="per IQR / SD"),
 dict(label="Adenocarcinoma,\nblack carbon", exposure="Per IQR residential black carbon, NIH-AARP", est=1.05, lo=1.00, hi=1.10, metric="HR", src="NIH-AARP PM2.5 components-lung cancer", inc="per IQR / SD"),
 dict(label="Child ARI, postnatal\nPM2.5 (34 SSA countries)", exposure="Postnatal satellite PM2.5 at DHS cluster (increment not stated in abstract; 95% credible interval), 129,313 children", est=1.12, lo=1.05, hi=1.20, metric="OR", src="DHS sub-Saharan ARI x NDVI"),
 dict(label="Grandchild asthma, grandmaternal\nprimary PM2.5 Q3 vs Q1", exposure="Grandmaternal pregnancy-year primary PM2.5, quartile 3 vs 1 (categorical contrast, DEHM/UBM), 85,963 Swedish children", est=1.09, lo=1.03, hi=1.15, metric="OR", src="Swedish three-generation asthma", inc="categorical contrast"),
 dict(label="Live birth after FET,\nPM10 Q4 vs Q1", exposure="PM10 in 30 d after blastocyst transfer, top vs bottom quartile (categorical contrast, city-wide monthly mean), 5,021 cycles", est=0.57, lo=0.34, hi=0.94, metric="aOR", src="Ulaanbaatar IVF cohort", inc="categorical contrast"),
 dict(label="Higher-risk PE,\nPM2.5 lag 0-3", exposure="3-day mean PM2.5 before ED admission (increment not stated in abstract), 168 patients", est=1.35, lo=1.14, hi=1.61, metric="aOR", src="Giresun pulmonary embolism severity"),
 dict(label="Higher-risk PE,\nPM2.5 lag 0-7", exposure="7-day mean PM2.5 before ED admission (increment not stated in abstract), 168 patients", est=1.25, lo=1.08, hi=1.45, metric="aOR", src="Giresun pulmonary embolism severity"),
 dict(label="Postoperative delirium,\nannual PM2.5", exposure="Annual residential PM2.5 (increment not stated in abstract), Qingdao surgical cohort", est=1.052, lo=1.004, hi=1.102, metric="OR", src="Qingdao postoperative delirium"),
 dict(label="Newborn rDNA copies,\n3rd-trimester PM2.5", exposure="Per SD third-trimester PM2.5 (DLM), newborn rDNA copy number, ENVIRONAGE (171)", est=-34.8, lo=-60.0, hi=-9.7, metric="beta (copies)", src="ENVIRONAGE rDNAcn", inc="per IQR / SD"),
 dict(label="Childhood rDNA copies,\npregnancy PM2.5", exposure="Per SD whole-pregnancy PM2.5, rDNA copy number at 4-6 y, ENVIRONAGE", est=-71.2, lo=-117.0, hi=-25.3, metric="beta (copies)", src="ENVIRONAGE rDNAcn", inc="per IQR / SD"),
]
L = [
 dict(n=4, note="IVF transfers; ENVIRONAGE;\nSwedish pregnancies; DHS prenatal"),
 dict(n=3, note="SSA ARI <5 y; Swedish asthma;\nENVIRONAGE at 4-6 y"),
 dict(n=0, note="none today"),
 dict(n=3, note="Ghana 45-65 y; stone\nworkers; IVF patients"),
 dict(n=3, note="Medicare dementia; NIH-AARP;\npostoperative delirium"),
]
