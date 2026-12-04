# -*- coding: utf-8 -*-
exec(open("authoring/2026-11-26/_src.py", encoding="utf-8").read())
P = [
 R(14, tier='C', basis='Review / no primary exposure', sub=corpus.MECH,
  short='Network toxicology + MR/SMR on public data: 187 PM2.5-MASLD overlap genes narrowed to GNMT (protective, OR 0.869) and LGALS3 (risk, OR 1.773) by eQTL Mendelian randomisation; docking of PM2.5 components',
  design='Modelling / inventory', pm='No exposure measured: PM2.5 targets from public toxicogenomic databases; docking of selected organic compounds and metal ions',
  geo='Not stated', endpoint='Candidate genes linking PM2.5 and MASLD',
  n="Database-driven study: PM2.5 targets and MASLD genes intersected (187 genes, 10 PPI hubs), then eQTL-based Mendelian randomisation and SMR narrowed them to GNMT (OR 0.869, 95% CI 0.794-0.951, protective) and LGALS3 (OR 1.773, 1.217-2.583, risk). Validation in three GEO datasets, xCell immune infiltration (more CD8+ T, B cells and M2 macrophages in MASLD), single-cell expression and docking of PM2.5 constituents. The MR ORs are gene-expression-to-MASLD estimates, not PM effects, and are not plotted. Weakness: no PM exposure anywhere - 'PM2.5 targets' are curated chemical-gene links - so the PM2.5 link is assumed, not tested. Relevance: none for measurement; a mechanistic hypothesis only."),
 R(15, tier='C', basis='Review / no primary exposure', sub=corpus.MECH,
  short='Network toxicology + two-stage ML: seven-gene PAH-liver signature (CYP2C19, MYC, EGR1, HMMR, ICAM1, MAPK3, NFE2L2) discriminates MASLD, AUC 0.953 train, 0.828 test, 0.978 in a 216-biopsy cohort',
  design='Machine-learning model', pm='No exposure measured: 570 PAH-related targets from databases intersected with liver-injury genes and hepatic transcriptomes',
  geo='Not stated', endpoint='Transcriptomic signature of PAH-related liver injury / MASLD',
  n="479 overlap candidates from 570 PAH targets and 12,072 liver-injury genes; network hubs intersected with differentially expressed genes in three merged hepatic cohorts (n=174) gave 32 candidates, reduced by LASSO, SVM-RFE and random forest to seven genes. An SVM risk score discriminated MASLD with AUC 0.953 (training), 0.828 (held-out) and 0.978 in an independent 216-biopsy cohort (10 controls, 206 cases), where probabilities were poorly calibrated. Weakness: PAH exposure is never measured in the cohorts, so the signature identifies MASLD, not PAH injury; the validation cohort has 10 controls. Relevance: none for measurement; motivates measuring particle-bound PAH rather than PM2.5 mass alone."),
]
