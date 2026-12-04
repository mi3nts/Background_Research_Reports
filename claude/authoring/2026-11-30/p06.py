# -*- coding: utf-8 -*-
exec(open("authoring/2026-11-30/_src.py", encoding="utf-8").read())
P = [
 R(99, tier='B', basis='Model (CTM / LUR / ML)', sub=corpus.REPR, affil="Not stated (deposit lacks affiliations)",
  short='756,973 Maryland singleton births 2011-2021: per 1 ug/m3 first-trimester PM2.5 -3.0 g (-4.2 to -1.8) birthweight for Black mothers vs -1.9 g (-2.8 to -1.0) non-Black; extreme-heat streaks add -3.5 to -4.9 g',
  design='Retrospective cohort', pm='County-level 24-h mean PM2.5 and temperature linked to birth certificates by trimester',
  geo='USA (Maryland)', endpoint='Birthweight (g)',
  n="Scientific Reports. Birth-certificate cohort of 756,973 singletons with county-level PM2.5 and heat streaks (>=3 days >=32.2 C). Per 1 ug/m3 PM2.5, birthweight fell by 3.0 g (95% CI 1.8-4.2) in trimester 1 for Black mothers and 1.9 g (1.0-2.8) for non-Black mothers, with weaker and inconsistent later-trimester estimates; heat streaks were associated with -3.5 to -4.9 g in Black mothers. Weakness: county-level exposure in a state with strong urban-rural gradients is coarse, induces Berkson-type error and may confound with county-level race composition; heat and PM2.5 models are reported separately in the abstract. Relevance: the race-specific contrast is exactly what tract- or sensor-level exposure would sharpen or dissolve."),
 R(95, tier='C', basis='Reference / regulatory monitor', sub=corpus.OTHR, affil="Universite libre de Bruxelles, Belgium; Nanjing Medical University, China",
  short='1,033 health-check adults in Nanjing: 5-year AQI per IQR PR 1.86 (1.63-2.14) for osteoporosis, Q4 vs Q1 PR 5.46 (3.33-8.97); PM2.5, PM10 and SO2 associated with lower T-scores',
  design='Cross-sectional study', pm='Five-year AQI and pollutant exposures by inverse distance weighting from nine monitors',
  geo='China (Nanjing)', endpoint='Osteoporosis by DXA (T-score <= -2.5)',
  n="Frontiers in Public Health. Single-centre health-examination records (men >= 50 and postmenopausal women; prevalence 25.8%) were linked to five-year AQI and pollutants interpolated from nine stations. AQI showed a nonlinear association: Q4 vs Q1 PR 5.46 (3.33-8.97), per IQR PR 1.86 (1.63-2.14), stronger in men (2.39 vs 1.52). PM2.5, PM10 and SO2 related to higher prevalence and lower T-scores; ozone did not. Weakness: a five-fold prevalence ratio across a within-city AQI gradient from nine monitors is implausibly large and points to selection (who attends this hospital from which district) or confounding by urbanicity, age and diet; cross-sectional. Relevance: a cautionary example of IDW from few monitors carrying a strong spatial confounding signal."),
 R(29, tier='C', basis='Model (CTM / LUR / ML)', sub=corpus.OTHR, affil="Not stated (Crossref deposit lacks affiliations)",
  short='Metadata only: air pollution, circulating proteomic signatures and risk of peptic ulcer in a large population-based study (Atmospheric Environment)',
  design='Metadata only: no abstract in Crossref at issue time', pm='Not available from metadata',
  geo='Not stated', endpoint='Not available (title: peptic ulcer risk)',
  n="Metadata only. Atmospheric Environment record without an abstract in Crossref. The title indicates a large population-based study, most likely UK Biobank given the 'circulating proteomic signatures' framing, linking long-term air pollution with incident peptic ulcer and testing proteomic mediation. Cohort, exposure metric and estimates cannot be stated from the deposit. Weakness: not assessable. Relevance: proteomic mediation analyses are proliferating on UK Biobank's single-year LUR exposures; whether such signatures add anything beyond exposure-error-limited associations is the open question."),
 R(32, tier='C', basis='Model (CTM / LUR / ML)', sub=corpus.NEU, affil="Not stated (Crossref deposit lacks affiliations)",
  short='Metadata only: fine particulate matter constituents, genetic predisposition and risk of late-onset schizophrenia (Atmospheric Environment)',
  design='Metadata only: no abstract in Crossref at issue time', pm='Not available from metadata (title indicates PM2.5 constituents)',
  geo='Not stated', endpoint='Not available (title: late-onset schizophrenia)',
  n="Metadata only. Atmospheric Environment record with no abstract in Crossref. The title indicates a cohort analysis of PM2.5 constituents and incident late-onset schizophrenia with a polygenic-risk interaction. Population, constituent model and estimates cannot be stated. Weakness: not assessable; constituent-specific associations in such designs usually rest on modelled speciation with high collinearity. Relevance: constituent resolution is beyond optical low-cost sensing, so these studies depend on CTM or reanalysis speciation."),
]
