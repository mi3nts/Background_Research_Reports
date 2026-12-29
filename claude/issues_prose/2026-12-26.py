# -*- coding: utf-8 -*-
HEAD = dict(long="26 December 2026", window="26 December 2026 (full day)", n=8, excl=20,
            bands=6, eff=0, tierA=1, meta=4)

SIGNAL = r"""{\sffamily\bfseries\small\color{Deep}A 1\,km PM$_{2.5}$ surface for all of Africa fits capital-city monitors well and transfers poorly: withheld-city $R^2$ 0.25, and per-site $r$ falls to 0.34 in Northern Africa.}\\[1.4mm]
\footnotesize
\textit{Earth Space Sci.} Satellite-adjusted GEOS-CF PM$_{2.5}$ (0.25$^\circ$) was downscaled to 0.01$^\circ$ with a continental random forest, calibrated against US Embassy monitors, 2019--2024. Random 10-fold $R^2\approx0.97$; ground data cut MAE from 16.93 to 4.76\,$\mu$g/m$^3$. Withheld years: $r\approx0.64$ ($R^2\approx0.38$); withheld cities: $r\approx0.55$ ($R^2\approx0.25$); per-site monthly $r$ 0.84 Central, 0.74 Western, 0.49 Eastern, 0.34 Northern Africa.
\textbf{Where it is weak:} random-fold scores are inflated by spatial autocorrelation; embassy monitors sit in capitals, so rural and dust-dominated areas are extrapolated.
\textbf{Why it matters here:} the city-withheld numbers are the honest skill, and they measure exactly what a low-cost network outside capitals would buy."""

CHANGED = [
r"""\textbf{Boxing Day window: half the admits are metadata-only.} Eight records admitted from 28 candidates; four (Indian menarche, Alpine size distributions, Korean emission sensitivity, Navarra indoor source apportionment) had no abstract at issue time and assert no finding. No PubMed sensing-axis record; Europe PMC returned nothing for the day.""",
r"""\textbf{Saharan dust in Houston: mass hides the hazard.} Speciated PM$_{10}$ during the 2020 ``Godzilla'' event: chemical mass balance attributes $\sim$52\,\% to African dust; the metals hazard index was exceeded on 4 of 16 dust days and calculated oxidative potential rose 21-fold (\textit{ACS ES\&T Air}).""",
r"""\textbf{Sensitive periods from national emission totals.} 605,096 HBSC adolescents in 30 countries: relatively higher PM$_{10}$ emissions at ages 2--7 associated with chronic pain, OR 1.02--1.06 per SD, no CIs in the abstract. Country-year emission totals are not exposure.""",
r"""\textbf{Mechanism for neutrophilic, steroid-poor PM asthma.} PM$_{2.5}$ activates cGAS--STING--TBK1 in neutrophils, up-regulating PD-L1 and driving NETosis and Th17 responses; neutrophil PD-L1 knockdown blunts both (mouse HDM model).""",
r"""\textbf{Exposure basis (x1).} Health-side records with a recoverable basis ($n=4$): two measured, one modelled and one proxy (national emissions); the only low-cost-sensor classification is the provisional one for the metadata-only Navarra indoor study.""",
]

CONT = r"""Built on the \textbf{28 December 2026} run (17:22 CST), which owes dailies 22--27 December and the W52 weekly; records were assigned to their earliest day across the set (\texttt{\_xday\_1228.py}). \textbf{26 December is covered in full}; low volume reflects the holiday."""

CAPS = {
"f1_subtopics": r"""Subtopic assignment of the 8 records across six bands: exposure assessment \& modelling 3 (Africa downscaling, Houston dust, Korean emission sensitivity), and one each for neuro / mental health (chronic pain), mechanistic toxicology, reproductive \& developmental (menarche), sensing, forecasting \& instrumentation (Alpine size distribution) and occupational \& indoor (Navarra).""",
"f2_design_endpoint": r"""Left --- architecture: metadata only 4, and one each for modelling (Africa downscaling), measurement campaign (Houston source apportionment), cross-sectional (HBSC multi-country survey) and experimental / toxicology (mouse PD-L1). Right --- endpoints are all singletons.""",
"f3_metric_geography": r"""Left --- particle metric: PM$_{2.5}$ only 4, and one each for PM$_{10}$ only (Houston), PM$_{2.5}$ with PM$_{10}$ jointly (HBSC emissions), size-resolved / number distribution (Alpine site) and unspeciated PM (Navarra indoor). Right --- geography: Europe 3 (HBSC 30 countries, Italy, Spain), and one each for Global / multi-region (Africa continental), North America (Houston), China (laboratory), South Asia (India) and East Asia excluding China (South Korea).""",
"f6_lifecourse": r"""Life-course windows. Childhood one record (European children, emission windows at ages 2--10); adolescence two (HBSC adolescents 11--15, Indian girls before menarche); no record addresses in-utero exposure, adults or older adults.""",
"f4_heatmap": r"""Subtopic $\times$ study architecture. With four metadata-only records the map is mostly singletons; exposure assessment holds the only multi-record cell group (modelling, measurement campaign, metadata only).""",
}

FOREST = r"""{\footnotesize\noindent\textit{No effect estimate with a confidence interval was reported in today's abstracts (the HBSC odds ratios are given without CIs), so the forest plot is omitted.}\par}"""

PROV = r"""Entry window \textbf{26 December 2026}, single day (Saturday, holiday). Harvester legs: \textbf{PubMed} health \textbf{3}, sensing \textbf{0}; \textbf{Europe PMC} \textbf{0}; \textbf{Crossref by ISSN} \textbf{21}; arXiv no record in window; OpenAlex HTTP harvester 403 (known). \textbf{PubMed connector} (EDAT 22--27 Dec; \texttt{\_conn\_1228.py}): 2 PMIDs bucketed to 26 Dec, 0 appended. \textbf{OpenAlex} publication-date leg (sensing 0, health 22): \textbf{4 appended}. \textbf{28 screened}, no earlier-day duplicates. Abstracts: efetch filled 3 of 3; Crossref/Semantic Scholar filled 0 of 6 queried.
\textbf{8 admitted}, \textbf{20 rejected} with logged reasons (\texttt{\_rej\_1228\_26.py}). Affiliations for all 8 from OpenAlex. Trial watch for 22--27 December is run once for the whole run and reported in the W52 weekly. Consensus, alphaXiv, Wiley, Scite and scholar/paper-search cross-checks not run for this window.
Abstracts remain the copyright of their publishers."""
