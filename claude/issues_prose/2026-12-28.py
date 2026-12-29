# -*- coding: utf-8 -*-
HEAD = dict(long="28 December 2026", window="28 December 2026 (full day)", n=16, excl=36,
            bands=9, eff=1, tierA=0, meta=4)

SIGNAL = r"""{\sffamily\bfseries\small\color{Deep}Heatwaves co-produce ozone and ultrafine particles under biogenic emissions, so the exposure that rises with heat stress is particle number, which mass-calibrated sensors do not see.}\\[1.4mm]
\footnotesize
\textit{PNAS.} A Texas A\&M field study finds that high wet bulb globe temperature consistently coincides with elevated O$_3$ and UFP ($<$100\,nm) number; isoprene emissions and O$_3$ rise exponentially over 20--40\,$^\circ$C even at low NO$_x$; UFPs are acid-dominated and contribute negligibly to PM$_{2.5}$ mass. The authors argue anthropogenic NO$_x$ control is the lever on both secondary pollutants.
\textbf{Where it is weak:} no health data, no concentrations or site in the abstract; ``nanotoxicity'' is inferred from composition, not measured.
\textbf{Why it matters here:} heat--air-quality surveillance built on PM$_{2.5}$ mass will report clean air on exactly the days when UFP number peaks; heat-health networks need number-capable counters at a subset of nodes."""

CHANGED = [
r"""\textbf{Sixteen records, one CI-bearing estimate.} 52 candidates after screening; 16 admitted, 36 rejected (mostly Crossref deposits from environmental and building journals with no PM content). Four records are carried on metadata alone (Elsevier deposits not yet in OpenAlex).""",
r"""\textbf{Component mixture and cognition.} CHARLS, 10,710 adults, new DL-RFF-BKMR model: the overall PM$_{2.5}$-component mixture association with cognition has a credible interval spanning zero; organic carbon 12-month cumulative effect $-1.802$ (95\,\% CrI $-2.640$ to $-0.678$), increment not stated (\textit{Front.\ Public Health}).""",
r"""\textbf{Indoor IoT enters a prenatal cohort.} APPO (Korea) blends station and indoor IoT PM$_{2.5}$ for 60 pregnancies; 15 and 10 urinary metabolites differ by fetal sex at FDR $<$ 0.05, both through pentose and glutathione pathways. A raw, uncalibrated 30-min multi-pollutant series from Tashkent (9,546 rows, 96.94\,\% complete) is the day's sensing deposit.""",
r"""\textbf{Exposure basis (x1).} Of the six records with a health outcome, two rest on measured exposure (APPO station + indoor IoT; Wuhan regulatory monitors), two on modelled or unstated surfaces (US national PM$_{2.5}$ series; CHARLS components), one on a chamber and one on questionnaire. APPO is the only health record using low-cost sensing.""",
]

CONT = r"""Built on the \textbf{29 December 2026} run (23:10 CST 28 December); after 22:00 CST, so 28 December is the newest buildable day. \textbf{28 December is covered in full}. Trial watch: ClinicalTrials.gov 1 record updated on 28 December (NCT08009300, RISE wildfire-smoke infant intervention, University of Washington/NIEHS, $n$=250, not yet recruiting) added; Amass TrialCore 25, none on topic."""

CAPS = {
"f1_subtopics": r"""Subtopic assignment of the 16 records: occupational \& indoor 4, exposure assessment 3, mechanistic toxicology 2, burden/policy 2, and one each for respiratory, reproductive, neuro, sensing and other clinical endpoints (9 of 10 bands populated).""",
"f2_design_endpoint": r"""Left --- study architecture: metadata only 4, measurement campaign 3, modelling 2, cohort 2, and one each ecological, time-series, cross-sectional, experimental/toxicology and review. Right --- endpoint families.""",
"f3_metric_geography": r"""Left --- particle metric: PM$_{2.5}$ only 7, unspeciated PM 3, PM$_{10}$ only 2, and one each ultrafine, PM$_{2.5}$+PM$_{10}$, composition and size-resolved. Right --- geography: global/multi-region 7 (five with no stated site, two non-geographic), China 2, Southeast Asia 2, and one each North America, Central Asia, East Asia ex-China, MENA and Europe.""",
"f6_lifecourse": r"""Life-course windows: in utero one record (APPO), working-age adults one (Bangkok survey, 18--60), older adults two (CHARLS 45+, Wuhan cataract patients).""",
"f4_heatmap": r"""Subtopic $\times$ study architecture for the 16 records; no cell holds more than two.""",
}

FOREST = r"""\noindent\begin{minipage}{\linewidth}\includegraphics[width=\linewidth]{\FIGDIR/f5_forest.png}
\figcap{One estimate: cognitive score $\beta=-1.802$ (95\,\% CrI $-2.640$ to $-0.678$), 12-month cumulative organic-carbon effect, CHARLS adults 45+; increment not stated in the abstract (plotted as per IQR/SD by convention).}\end{minipage}"""

PROV = r"""Entry window \textbf{28 December 2026}, single day (Monday). Harvester legs: \textbf{PubMed} health \textbf{14}, sensing \textbf{0}; \textbf{Europe PMC} \textbf{4}; \textbf{Crossref by ISSN} \textbf{34} (\texttt{\_xrchunk\_1222.py}, two slices); arXiv no record in window; OpenAlex HTTP harvester 403 (known). \textbf{PubMed connector} (EDAT 28 Dec; \texttt{\_conn\_1229.py}): health 7, instrumentation 0; 1 seen, 6 already harvested, 0 appended. \textbf{OpenAlex} publication-date leg (sensing 1, health 5): 3 appended. 3 already seen $\rightarrow$ \textbf{52 candidates}. Abstracts: efetch filled 13 of 13; Crossref and OpenAlex returned none for the five Elsevier deposits.
\textbf{16 admitted}, \textbf{36 rejected} with logged reasons (\texttt{\_rej\_1229\_28.py}). Affiliations: OpenAlex for 7, PubMed XML for 3; 6 not returned (left blank). medRxiv epidemiology (28 Dec) 5, none on PM. Consensus, alphaXiv, Wiley, Scite and scholar/paper-search cross-checks not run for this window.
Abstracts remain the copyright of their publishers."""
