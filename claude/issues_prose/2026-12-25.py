# -*- coding: utf-8 -*-
HEAD = dict(long="25 December 2026", window="25 December 2026 (full day)", n=8, excl=27,
            bands=5, eff=4, tierA=1, meta=1)

SIGNAL = r"""{\sffamily\bfseries\small\color{Deep}Preconception is a measurable window: in 11,504 Nanjing pregnancies, PM$_{2.5}$ in the month before conception tracked gestational hypothyroidism, and in a separate prospective cohort it tracked lower free thyroxine, with organic matter and black carbon carrying the mixture weight.}\\[1.4mm]
\footnotesize
\textit{Environ.\ Sci.\ Technol.} Retrospective cohort: first preconception month OR 1.161 (1.031--1.307), Holm-adjusted $P=0.042$, heterogeneity across monthly windows $P=0.009$. Prospective cohort ($n=577$): FT4 $\beta=-0.484$ ($-0.732$ to $-0.236$). 47 urinary metabolites were associated with both PM$_{2.5}$ and FT4 after FDR correction.
\textbf{Where it is weak:} the exposure increment is not stated in the abstract, adjacent monthly windows are highly collinear, and a single significant month among several is fragile even after Holm correction.
\textbf{Why it matters here:} month-resolved, constituent-resolved preconception exposure needs residential histories and speciation that annual model surfaces cannot supply."""

CHANGED = [
r"""\textbf{Christmas Day is a holiday-thin window.} 51 candidates reached screening (16 more were earlier-day duplicates already assigned to 22--24 December); eight are admitted, one of them metadata-only; a ninth (incense-smoke deposition on contact lenses) was held out because its DOI does not resolve. No PubMed sensing-axis record was deposited.""",
r"""\textbf{Coarse dust and optical sensors.} A Texas Tech evaluation of Clarity Node-S low-cost sensors in a dust-affected semi-arid city adds a coarse-mode predictor to the calibration (\textit{Atmos.\ Pollut.\ Res.}; metadata only, no finding asserted). It is the day's only low-cost-sensor record and addresses the best-documented structural bias of optical PM$_{2.5}$ sensing.""",
r"""\textbf{PM$_{10}$ element mixtures and birth weight in Callao.} In 32,104 births the overall mixture was null (QGCOMP); only second-trimester crustal ($-14.1$\,g, $-26.4$ to $-1.9$) and V--Zn ($-20.8$\,g, $-40.0$ to $-1.6$) components lowered median birth weight, from two district-level exposure units.""",
r"""\textbf{Two Jakarta ecological studies point opposite ways.} Monthly PM$_{2.5}$ correlated with asthma incidence in Central Jakarta ($r=0.752$, 12 months) but not with ARI cases across DKI Jakarta ($R^2=0.013$). Neither adjusts for season; both are uninformative about causation.""",
r"""\textbf{Forecast skill against a model, not the ground.} An Indonesian XGBoost early-warning system cuts 6--24\,h MAE by up to 24.5\,\% and reaches CSI 0.939, but is trained and verified on CAMS PM$_{2.5}$.""",
r"""\textbf{Exposure basis (x1).} Of the five health-side records with a recoverable basis, three rest on measured PM (monitors in Callao and Jakarta) and two on modelled or satellite-fused surfaces (Nanjing, India); the single low-cost-sensor record is on the measurement side.""",
]

CONT = r"""This issue is built on the \textbf{28 December 2026} run (started 17:22 CST, 23:22 UTC). \texttt{last\_entry\_date} stood at 21 December; before 22:00 CST the newest buildable day is 27 December, so this run owes six dailies (22--27 December) and the W52 weekly (20--26 December). A cross-day candidate set was built first (\texttt{\_xday\_1228.py}) and each record assigned to its earliest day. \textbf{25 December is covered in full}; the window is thin because of the holiday, not because a leg failed."""

CAPS = {
"f1_subtopics": r"""Subtopic assignment of the 8 records across five bands: reproductive \& developmental 2, respiratory \& allergic 2, sensing, forecasting \& instrumentation 2, and one each for exposure assessment \& modelling and burden, policy \& mitigation.""",
"f2_design_endpoint": r"""Left --- architecture of the 8 records: observational cohort 2 (Nanjing, Callao), modelling 2 (CAMS forecasting, Landsat PM$_{10}$ regression), ecological 2 (the two Jakarta studies), cross-sectional 1 (Indian survey with wind-direction instrument) and metadata only 1 (Clarity Node-S). Right --- endpoints are all singletons.""",
"f3_metric_geography": r"""Left --- particle metric: PM$_{2.5}$ only 6, PM$_{10}$ only 2 (Callao elements, Makassar). Right --- geography: Southeast Asia 4 (all Indonesian), and one each for China, Latin America (Peru), South Asia (India) and Global / not stated (the metadata-only sensor record).""",
"f6_lifecourse": r"""Life-course windows. In utero / perinatal three records (Nanjing pregnancies, Callao births, Indian deliveries); working-age adults one (Jakarta residents, ecological); no record addresses childhood, adolescence or older adults.""",
"f4_heatmap": r"""Subtopic $\times$ study architecture. Eight records spread thinly: both cohorts sit in reproductive \& developmental, both ecological studies in respiratory, the two modelling records split between sensing and exposure assessment.""",
}

FOREST = r"""\noindent\begin{minipage}{\linewidth}\includegraphics[width=\linewidth]{\FIGDIR/f5_forest.png}
\figcap{Ratio scale, one estimate: gestational hypothyroidism after first-month preconception PM$_{2.5}$, OR 1.161 (1.031--1.307), Nanjing; increment not stated in the abstract.}\end{minipage}

\vspace{2mm}
\noindent\begin{minipage}{\linewidth}\includegraphics[width=\linewidth]{\FIGDIR/f5_forest_2.png}
\figcap{Difference scale, three estimates on different units (not comparable with each other): free thyroxine $\beta=-0.484$ ($-0.732$ to $-0.236$) per unstated PM$_{2.5}$ increment (Nanjing prospective cohort); median birth weight $-14.1$\,g ($-26.4$ to $-1.9$) for the second-trimester crustal PM$_{10}$ component and $-20.8$\,g ($-40.0$ to $-1.6$) for the V--Zn component (Callao, sparse-PCA scores).}\end{minipage}"""

PROV = r"""Entry window \textbf{25 December 2026}, single day (Friday, holiday). Harvester legs: \textbf{PubMed} health \textbf{3}, sensing \textbf{0}; \textbf{Europe PMC} \textbf{20}; \textbf{Crossref by ISSN} \textbf{23}; arXiv returned no record dated in the window; the OpenAlex HTTP harvester leg returned 403 (known). \textbf{PubMed connector} (EDAT 22--27 December, health and instrumentation axes separately; \texttt{\_conn\_1228.py}): 3 PMIDs bucketed to 25 Dec, 0 appended. \textbf{OpenAlex} publication-date leg (public API, sensing 4, health 46): \textbf{7 appended}. 51 screened; the cross-day pass removed 16 records already assigned to 22--24 December $\rightarrow$ \textbf{35 candidates}. Abstracts: efetch filled 2 of 2; Crossref/Semantic Scholar filled 0 of 2 queried (Clarity Node-S carried as metadata-only).
\textbf{8 admitted}, \textbf{27 rejected} with logged reasons (\texttt{\_rej\_1228\_25.py}; the incense/contact-lens record failed the DOI gate, 404, and was moved to the rejected log). Affiliations for all 8 records from OpenAlex. Trial watch for 22--27 December is run once for the whole run and reported in the W52 weekly. Consensus, alphaXiv, Wiley, Scite and scholar/paper-search cross-checks not run for this window.
Abstracts remain the copyright of their publishers."""
