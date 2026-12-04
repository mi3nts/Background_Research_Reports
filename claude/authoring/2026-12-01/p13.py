# -*- coding: utf-8 -*-
exec(open("authoring/2026-12-01/_src.py", encoding="utf-8").read())
P = [
 R(134, tier='C', basis='Genetic / biomarker proxy', sub=corpus.OTHR, affil="",
  short='Bidirectional MR (UK Biobank pollution GWAS; FinnGen and GCST urticaria): no association for PM2.5 OR 1.105 (0.781-1.565), PM10, PM2.5-10, PM2.5 absorbance, NOx or NO2 in either direction',
  design='Observational - cross-sectional', pm='Genetic instruments for UK Biobank residential PM2.5, PM10, PM2.5-10, PM2.5 absorbance, NOx, NO2',
  geo='Europe (UK Biobank, FinnGen)', endpoint='Urticaria',
  n="Two-sample bidirectional Mendelian randomization used openGWAS summary statistics for six UK Biobank air-pollution traits (n 423,796-456,380) and urticaria in FinnGen (n 217,530) and a GWAS Catalog dataset (n 483,949). IVW estimates in FinnGen were all null, e.g. PM2.5 OR 1.105 (0.781-1.565), PM2.5-10 1.421 (0.876-2.305), PM2.5 absorbance 0.934 (0.693-1.258); the second dataset and reverse MR were also null. Weakness: 'genetic instruments for residential air pollution' capture residential sorting, not exposure biology, so the exclusion restriction is doubtful and the design cannot test a PM effect. Relevance: none for measurement; logged because genetic-proxy designs keep appearing as PM evidence."),
 R(137, pmid="", tier='C', basis='Lab / research instrument', sub=corpus.MECH, affil="",
  short='Nascent-RNA functional genomics of PM-exposed airway epithelium prioritises asthma/COPD GWAS regulatory elements, nominating hyaluronic acid metabolism and TOMM7 as targets',
  design='In vitro (cell lines)', pm='Particulate matter exposure of airway epithelial models (dose and source not in abstract)',
  geo='USA', endpoint='Exposure-responsive regulatory elements at asthma/COPD risk loci',
  n="A functional genomics pipeline - nascent RNA sequencing of exposed airway epithelium, genetic prioritisation of asthma and COPD loci, and regulatory-element correlation - identified transcriptional mechanisms linking particulate exposure with disease risk. Functional follow-up supported hyaluronic acid metabolism and TOMM7 regulation as plausible targets in airway models and primary human data. Weakness: particle type, dose and exposure duration are not given in the abstract; targets are hypotheses the authors say need validation. Relevance: mechanistic only; no measurement implication."),
 R(15, tier='C', basis='Lab / research instrument', sub=corpus.MECH, affil="Southern Medical University, China; Southern Medical University, China",
  short='Ten passages of PM2.5 exposure transform human fibroblast-like synoviocytes into an RA-like phenotype; HECW2 up-regulation drives chromosome missegregation and cGAS-STING inflammation',
  design='Experimental / toxicology', pm='PM2.5 suspension applied to synoviocytes over ten passages (dose not in abstract)',
  geo='China (laboratory)', endpoint='Synoviocyte proliferation, invasion, cytokines; HECW2/cGAS-STING pathway',
  n="Normal human fibroblast-like synoviocytes were exposed to PM2.5 over ten successive passages, producing a chronically transformed line (PM-HFLS) resembling rheumatoid arthritis synoviocytes, with enhanced proliferation and invasion in vitro and in vivo and raised pro-inflammatory cytokines in cell and animal models. Transcriptomics showed strong HECW2 up-regulation, also found in RA patient synovium; HECW2 induced chromosome missegregation and activated cGAS-STING signalling. Weakness: PM2.5 source and dose are not reported in the abstract; direct particle contact with synoviocytes does not mirror inhaled exposure. Relevance: mechanistic support for the inconsistent PM2.5-RA epidemiology; no measurement implication."),
 R(139, tier='B', basis='Model (CTM / LUR / ML)', sub=corpus.OTHR, affil="",
  short='Metadata only: long-term exposure to carbonaceous PM2.5 constituents and mortality across 116 diseases among 501,973 adults (Ecotoxicol Environ Saf)',
  design='Metadata only (no abstract)', pm='Not stated (carbonaceous PM2.5 constituents)',
  geo='China', endpoint='Not stated (cause-specific mortality, 116 diseases)',
  n="Metadata only: no abstract retrieved at screening. The title reports long-term exposure to carbonaceous PM2.5 constituents (black carbon and organic matter) and mortality across 116 diseases in 501,973 adults, published in Ecotoxicology and Environmental Safety; the cohort size matches the China Kadoorie Biobank, though this is not stated in the metadata. No finding is asserted. Relevance: a phenome-wide mortality scan by constituent; flagged for full-text follow-up on exposure model and multiple-testing control."),
]
