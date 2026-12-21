# -*- coding: utf-8 -*-
"""Author build/w50/weekly.tex for W50 (6 - 12 Dec 2026) from the W49 source (2026-12-21 run).
Numbers from _wkstats_1221_w50.py; captions in _wk_1221_w50_caps.py (checked against rendered figures).
Written to a private path; copied to build/weekly.tex only under build/lock_rollup (W51 builds concurrently)."""
import json
s = open("issues/weekly_2026-12-05.tex").read()
def rep(old, new):
    global s
    assert old in s, old[:70]; s = s.replace(old, new)
rep(r"\newcommand{\DIGESTDATE}{5 December 2026}", r"\newcommand{\DIGESTDATE}{12 December 2026}")
rep(r"\newcommand{\PERIODSTART}{29 November 2026}", r"\newcommand{\PERIODSTART}{6 December 2026}")
rep(r"\newcommand{\PERIODEND}{5 December 2026}", r"\newcommand{\PERIODEND}{12 December 2026}")
rep(r"\mbox{220 records pooled from 7 daily issues}", r"\mbox{158 records pooled from 7 daily issues}")
i = s.index(r"\begin{minipage}[t]{0.190\linewidth}\metric{220}"); j = s.index(r"\vspace{6mm}", i)
s = s[:i] + r"""\begin{minipage}[t]{0.190\linewidth}\metric{158}{RECORDS POOLED\\(158 UNIQUE DOIs)}{Deep}\end{minipage}\hfill
\begin{minipage}[t]{0.190\linewidth}\metric{37\%}{MEASUREMENT SIDE\\(58 RECORDS)}{Teal}\end{minipage}\hfill
\begin{minipage}[t]{0.190\linewidth}\metric{8}{LOW-COST SENSOR\\RECORDS (5\%)}{Sky}\end{minipage}\hfill
\begin{minipage}[t]{0.190\linewidth}\metric{47}{POOLED EFFECT\\ESTIMATES (47 WITH A CI)}{Amber}\end{minipage}\hfill
\begin{minipage}[t]{0.190\linewidth}\metric{29}{ABSTRACT-FREE\\(18\% OF WEEK)}{Clay}\end{minipage}

""" + s[j:]

T = json.load(open("state/trials.json"))
ntr = len([k for k, v in T.items() if isinstance(v, dict) and "title" in v]); nwin = len(T.get("windows", []))
TRIALS = (r"""\textbf{Trial watch.} Three query windows touch the week. \textbf{1--11 December} (ClinicalTrials.gov
\texttt{LastUpdatePostDate} 8 hits; Amass TrialCore 25) added the five registrations reported in W49 (EXPAIR
NCT07966608, PIKAS NCT07261423, the Colorado DIY air-cleaner stepped-wedge NCT07815652, KCT0012329, NCT07975123).
\textbf{11 December} (CT.gov 3, Amass 25) added none. \textbf{12--20 December} (CT.gov 2 hits, both already stored:
EXPAIR, which opened on 11 December in Cotonou, and INTERLUNG NCT07540000, Bhaktapur; Amass 25 by write date, the
PM-relevant entries being long-completed chamber and education studies) added none. \textbf{No new registration
this week.} EXPAIR is the one trial in the watch that tests a sensor-to-person information loop (personal alerts
from forecast exposure) against an exposure outcome in a low-income setting; its primary outcome is acute asthma
episodes, not measured personal PM. \texttt{trials.json} holds \textbf{%d trials} over %d query windows;
\texttt{analyze\_endpoints} was not run.""" % (ntr, nwin))

i = s.index("% -------------------------------------------------------------- week in one box")
j = s.index("% -------------------------------------------------------------- digest")
SEC = lambda t, r=r"\vspace{2.5mm}": "\\section*{\\sffamily\\bfseries\\color{Deep}%s}\n\\vspace{-1.5mm}{\\color{Teal}\\rule{\\linewidth}{1.1pt}}%s\n\n" % (t, r)
BRK = "\\par\\vskip 0pt plus 14\\baselineskip\\penalty-200\\vskip 0pt plus -14\\baselineskip\n"
CAP = dict(F2A="F2A", F1="F1", F3="F3", F6="F6", F4="F4", FO1="FO1", FO2="FO2", FO3="")
exec(open("_wk_1221_w50_caps.py", encoding="utf-8").read(), {"CAP": CAP})
body = "% -------------------------------------------------------------- week in one box\n" + SEC("The week in one paragraph") + r"""\begin{keybox}
{\sffamily\bfseries\small\color{Deep}The week low-cost sensing measured the limit of its own spatial contrast. Across 51
corrected TSI BlueSky monitors in two Gulf Coast refinery cities, date explains 84.6\,\% of site-day PM$_{2.5}$
variance and site 3.3\,\%; the residual P90--P10 contrasts between homes (1.39 and 1.01\,$\mu$g/m$^3$) cannot be told
apart from inter-sensor calibration uncertainty. In the same week a sensor-fed constituent surface delivered the first
health estimate with an interval on a low-cost network exposure (UCLA ischemic placental disease, brake-wear barium OR
1.7, 1.1--2.7, per IQR) --- built on 178 women and with no residential skill reported.}\\[1.4mm]
\footnotesize
\textbf{Scale.} \textbf{158 records} over seven issues on daily totals of 10, 24, 27, \textbf{30}, 18, 23 and 26 ---
down from W49's 220, which the newly added OpenAlex publication-date leg had inflated, and back in the band of the
weeks before it (151, 145, 157, 151, 135). \textbf{All ten subtopics populated} for the twelfth week running.

\textbf{The measurement side held at 37\,\%} (58 records): \textit{Exposure assessment \& modelling} 43
$\rightarrow$ \textbf{31}, \textit{Sensing} 37 $\rightarrow$ \textbf{27}. Share series 40, 39, 38, 36, 36,
\textbf{37\,\%}.

\textbf{Two bands grew against a smaller week.} \textit{Respiratory \& allergic} 14 $\rightarrow$ \textbf{15} and
\textit{Cardiovascular \& metabolic} 11 $\rightarrow$ \textbf{12}; everything else fell: \textit{Burden} 33
$\rightarrow$ 19, \textit{Occupational \& indoor} 25 $\rightarrow$ 20, \textit{Mechanistic} 18 $\rightarrow$ 10,
\textit{Other clinical} 13 $\rightarrow$ 10, \textit{Reproductive} 11 $\rightarrow$ 8, \textit{Neuro / mental
health} 15 $\rightarrow$ \textbf{6}.

\textbf{Estimates: 47, every one with an interval} (twelfth complete week), one per 3.4 records against one per 4.7
last week. 40 on ratio scales (RR 14, aOR 13, HR 6, OR 6, IRR 1) and 7 on difference scales (\% change 4, FEV$_1$/FVC
percentage points 1, FVC litres 1, telomere $\beta$ 1).

\textbf{Abstract gap 29 of 158 (18\,\%)}, from 14\,\%. \textbf{Tier mix 21 A, 63 B, 74 C} --- tier A at
\textbf{13\,\%}, from 10\,\%.
\end{keybox}

\clearpage

% -------------------------------------------------------------- trend
""" + SEC("Subtopic trend and inflection") + r"""\noindent\includegraphics[width=\linewidth]{\FIGDIR/w1_subtopic_trend.png}
\figcap{""" + CAP["W1"] + r"""}

\footnotesize
\textbf{Expanding.} \textit{Respiratory \& allergic} 14 $\rightarrow$ \textbf{15}, carried by large administrative
and cohort designs: the Korean NHIS case-crossover (1.43 million COPD patients, 992,814 severe exacerbations; PM$_{2.5}$
OR 1.015, 1.011--1.018, before the pandemic and an implausible 0.918 during it, which the authors attribute to
outcome under-recording), RHINE (5,299 adults; joint quartile of nine PM$_{2.5}$/NO$_2$/O$_3$ components OR 2.24,
1.33--3.78, with the weight on the gases, not PM), CLSA lung function under combined high O$_3$ and PM$_{2.5}$
(FVC $-0.095$\,L, $-0.118$ to $-0.069$) and the Kuitun dual-date influenza analysis. \textit{Cardiovascular \&
metabolic} 11 $\rightarrow$ 12: the US heat--fire mortality series (34.6 million deaths, 3,103 counties; same-day RR
1.04, 1.02--1.06, on fire-PM$_{2.5}$ days and 1.11, 1.08--1.14, for the heat interaction), the CHARLS
cardiometabolic cohort, a European cardiorespiratory meta-analysis (cardiovascular morbidity RR 1.23, 1.08--1.39,
per 10\,$\mu$g/m$^3$ PM$_{2.5}$) and a seven-cohort atrial fibrillation meta-analysis (HR 1.08, 1.03--1.13, that two
administrative cohorts carry at 88\,\% of the weight).

\vspace{1.2mm}
\textbf{Contracting.} \textit{Neuro / mental health} 15 $\rightarrow$ \textbf{6}, after W49's LASI and Medicare
dementia cluster; what remains is small and heterogeneous (Tarragona CBCL, Shanghai prenatal UFP and suspected
developmental coordination disorder, a New York school-district machine-learning ranking, a five-province adolescent
aggression survey, two animal studies). \textit{Burden} 33 $\rightarrow$ 19 lost its large modelling pieces.

\vspace{1.2mm}
\textbf{Emerging: particle number and smoke.} Two national-scale birth analyses put \textbf{ultrafine number}
on the exposure axis in one week --- Iran (1.53 million births; preterm birth aOR 1.112, 1.103--1.123, per IQR of
7,767 particles/cm$^3$, rising to 1.380 for extremely preterm birth) and Shanghai (suspected developmental
coordination disorder aOR 1.17, 1.02--1.36, per IQR of 3,075 particles/cm$^3$ in early pregnancy) --- while a Beijing
size-distribution study attributes 19.8\,\% of end-of-event PM$_{2.5}$ to grown new particles on NPF days. None says
how number was measured or modelled at residences; this is where optical mass sensors are blind. \textbf{Wildfire
smoke} recurs as the exposure in four health records (US heat--fire mortality, the January 2025 Los Angeles fires in
3.7 million Kaiser members, the PHIS sickle-cell case-crossover, rural Washington parents) and one sensing record
(Porto low-cost sensors plus air cleaners, metadata only).

\vspace{1.2mm}
\textbf{The inflection worth naming.} \textbf{Low-cost sensing fell back in volume (18 $\rightarrow$ 8 records) but
produced the week's most consequential number for network design.} The Gulf Coast campaign (\textit{Air Qual Atmos
Health}) corrects 41 QC-passed BlueSky units against one regulatory monitor ($R^2$ 0.814 $\rightarrow$ 0.888, RMSE
5.51 $\rightarrow$ 1.40\,$\mu$g/m$^3$) and then shows that, once the shared temporal signal is removed, the
between-home contrast it was deployed to resolve sits inside inter-sensor calibration error. The NYC PACK backpack
(\textit{JGR Atmospheres}) finds every gridded or regulatory product reading street-level PM$_{2.5}$ low by up to
8\,$\mu$g/m$^3$ ($-53$\,\%), PurpleAir least ($-3$\,$\mu$g/m$^3$) --- but without characterising its own optical
bias. A redundant-node agreement study (36,650 pairs) finds PM$_{2.5}$ and PM$_{10}$ disagreement between co-sited
nodes that survives hourly averaging, while temperature and RH agree (CCC 0.98). Detroit co-designed a 52-monitor
network from two sensor types with no performance data yet. \textbf{Read together}: intra-urban contrast is small
relative to unit-to-unit error, so siting density buys little unless calibration uncertainty is budgeted per unit.

\vspace{1.2mm}
\textbf{Last week's test} (a health estimate with an interval whose exposure comes from a corrected low-cost network
validated site-held-out, or a field RH correction with co-located reference data) \textbf{was met in part on both
arms.} UCLA's ischemic placental disease ORs (brake-wear barium 1.7, 1.1--2.7; tire-wear zinc 1.4, 0.86--2.4) rest on a
constituent model that ingests a low-cost PM$_{2.5}$ network, but no site-held-out skill is reported. The Gulf Coast
correction is a field correction against a co-located reference, but pollutant-specific rather than RH-dependent, and
anchored to a single monitor across two cities.

\vspace{2mm}
\noindent\includegraphics[width=\linewidth]{\FIGDIR/f2a_architecture.png}
\figcap{""" + CAP["F2A"] + r"""}

\clearpage
% -------------------------------------------------------------- pooled analytics
""" + SEC("Pooled analytics", r"\vspace{3mm}") + r"""\noindent\includegraphics[width=\linewidth]{\FIGDIR/f1_subtopics.png}
\figcap{""" + CAP["F1"] + r"""}

\vspace{2mm}
\noindent\includegraphics[width=\linewidth]{\FIGDIR/f3_metric_geography.png}
\figcap{""" + CAP["F3"] + r"""}

\vspace{2mm}
\noindent\includegraphics[width=\linewidth]{\FIGDIR/f6_lifecourse.png}
\figcap{""" + CAP["F6"] + r"""}

\clearpage

\noindent\includegraphics[width=\linewidth]{\FIGDIR/f5_forest.png}
\figcap{""" + CAP["FO1"] + r"""}

\vspace{2mm}
\IfFileExists{\FIGDIR/f5_forest_2.png}{\noindent\includegraphics[width=\linewidth]{\FIGDIR/f5_forest_2.png}
\figcap{""" + CAP["FO2"] + r"""}}{}

\vspace{2mm}
\IfFileExists{\FIGDIR/f5_forest_3.png}{\noindent\includegraphics[width=\linewidth]{\FIGDIR/f5_forest_3.png}
\figcap{""" + CAP["FO3"] + r"""}}{}

\vspace{2mm}
\noindent\includegraphics[width=\linewidth]{\FIGDIR/f4_heatmap.png}
\figcap{""" + CAP["F4"] + r"""}

\vspace{4mm}

% -------------------------------------------------------------- exposure basis and funnel
""" + BRK + SEC("Exposure basis and the effect funnel") + r"""\footnotesize
\textbf{Exposure basis (x1).} 8 of 158 records rest on a low-cost sensor or network (5\,\%), against 18 (8\,\%) last
week and 5 (3\,\%) the week before: the Gulf Coast BlueSky campaign, Detroit's co-designed network, the Los Angeles
multi-pollutant network decomposition, the UCLA constituent surface, a redundant IoT-node agreement study, an IoT
digital twin for indoor microplastics, and two metadata-only indoor deployments (six-city sensor-controlled hybrid
ventilation; Porto wildfire sensors plus air cleaners); 22 rest on reference or regulatory monitors. 4 rest on a personal or wearable monitor (Blantyre MicroAeth
BC on waste-burning days, 12.8 vs 2.5\,$\mu$g/m$^3$ for burners vs non-burners; Agbogbloshie breathing-zone PM;
Beijing schoolchildren's PAH samplers; the NYC PACK backpack). On the health side, where a basis is recoverable
(n=77), \textbf{56\,\% measured, 34\,\% modelled or satellite-fused, 10\,\% proxy}, against 52/40/8 last week and the
October baseline 36/42/22. Much of the measured share is laboratory and occupational exposure (Melbourne filter
extracts on Calu-3 cells, Beijing real-world rat exposures, Agbogbloshie); the large epidemiology (Scotland births,
Iran UFP, US heat--fire, Los Angeles fires, RHINE, CHARLS) remains on modelled surfaces, and the Korean COPD and Kuitun
analyses on station data. \emph{Two of the 47 estimates (UCLA barium and zinc) rest on a surface that ingests
low-cost sensor data.}

\vspace{1.5mm}
\textbf{Increments and precision (x2).} Of the 40 ratio estimates, 14 are per 10\,$\mu$g/m$^3$, 11 per IQR or SD, 6
categorical contrasts, 2 per 1\,$\mu$g/m$^3$, and \textbf{7 are ``increment not recorded''} --- 18\,\%, down from
28\,\% last week, as meta-analyses harmonised to 10\,$\mu$g/m$^3$ (Europe, POI, AF, head and neck cancer) entered.
The unclassed seven are the Korean COPD pair, the Tarragona CBCL pair, Wanzhou AECOPD, the Georgia breast-cancer
case-only OR and the lung-cancer surgery meta-analysis. The Egger intercept is \textbf{3.75 (SE 1.33, n=40)}, against
2.62 (SE 0.63, n=32) last week: the same small-study asymmetry, less tightly estimated. The 40 come from 21 sources
with nested sets of 2--5, so the intercept is descriptive. The funnel is \textbf{not} a pooled estimate: increments,
contrasts and endpoints differ, and many estimates share a sample.

\vspace{1.5mm}
\textbf{Within-family heterogeneity.} \textbf{No family qualifies, and no I$^2$ is reported.} The repeated endpoint
families are within-study (CHARLS CVD per 10\,$\mu$g/m$^3$ for PM$_1$, PM$_{2.5}$, PM$_{10}$: HR 1.05--1.06; the
Iran preterm-birth severity gradient; the European meta-analysis's own pooled outcomes), not independent estimates.
Preterm birth appears in Iran (UFP per IQR) only; the cardiovascular estimates span mortality, morbidity and AF with
different increments.

\vspace{4mm}

% -------------------------------------------------------------- venues + trials
""" + BRK + SEC("Venues, groups, trial watch, and what the pipeline did") + r"""\footnotesize
\textbf{Venues.} \textit{Atmosphere} leads at \textbf{8}, then \textit{Ecotoxicol Environ Saf} 6, \textit{Atmospheric
Environment}, \textit{Building and Environment} and \textit{Environ Sci Technol} 5 each, \textit{J Hazard Mater} and
\textit{Atmospheric Pollution Research} 4 each, \textit{J Expo Sci Environ Epidemiol} 3. Research Square, which led
the sensing preprints in W49, drops out of the top eight.

\vspace{1.5mm}
\textbf{Recurring groups.} The \texttt{affil} field is empty or ``not stated / not recorded'' for """ + "%NOAFF%" + r""" of 158
records, mostly Crossref deposits without affiliations. \textbf{One cluster reaches three records}: \textbf{Peking
University} --- the Beijing real-world rat exposure with breath biomarkers, a GEOS-Chem run with a full-volatility
organic emission inventory, and a review of PM$_{2.5}$-induced cGAS--STING activation; mechanistic and chemical, with
no shared sensing thread. \textbf{Chiang Mai University} recurs twice (a rural maize-burning mixed-methods study; a
human PM$_{2.5}$ metabolomics review). Scite counts were not retrieved; for records days old they would be
uninformative.

\vspace{1.5mm}
""" + TRIALS + r"""

\vspace{1.5mm}
\textbf{What the harvesting legs did.} \textbf{PubMed E-utilities} health 7--19/day, sensing 0--2/day;
\textbf{Europe PMC} 11--43/day; \textbf{Crossref-by-ISSN} 9--74/day (9 on Sunday 6 December); the \textbf{PubMed
connector} (EDAT search) returned 6--16 PMIDs/day; the \textbf{OpenAlex publication-date leg} appended 5--16
records/day after the off-topic title screen on six of the seven days (11 December used the connector, 1+1 hits).
\textbf{arXiv} had nothing in window; the OpenAlex created-date harvester still returns 403. \textbf{medRxiv, alphaXiv,
Wiley Scholar Gateway, Consensus, Scite} and the scholar\_mcp cross-checks were not run on these days. The week was
built by three runs: 6--10 December on the 11 December $\sim$19:00 CST run, 11 December on the 12 December 05Z run,
and 12 December (with 13--20 December) on the \textbf{21 December run}, which also built this rollup --- the
scheduled runs of 12--20 December did not fire. Defects carried: \texttt{\_screen\_0929.py} still does not exclude
\texttt{rejected.jsonl} (handled by the cross-day script); OpenAlex PMIDs are now dropped at merge.

\vspace{2mm}
% -------------------------------------------------------------- gaps
""" + SEC("Open gaps") + r"""\footnotesize
\begin{itemize}
\item \textbf{Calibration uncertainty versus contrast.} The Gulf Coast result says intra-urban contrasts of about
1\,$\mu$g/m$^3$ are within unit-to-unit error after correction. Networks deployed for environmental-justice contrasts
need per-unit uncertainty carried into the exposure contrast, not a network-wide $R^2$.

\item \textbf{Sensor-fed health estimates without validation at residences.} UCLA's constituent surface ingests a
low-cost network but reports no skill at the homes it assigns; 178 women and correlated exposures leave the OR fragile.

\item \textbf{Number concentration.} Two national UFP birth analyses and an NPF mass budget in one week; none states
the residential number model or its ground truth.

\item \textbf{Reference products read low at street level.} PACK says regulatory, CTM and geostationary PM$_{2.5}$
miss street-scale exposure by up to half --- if PACK's own optical bias holds up.

\item \textbf{Outcome ascertainment.} The Korean pandemic reversal and the Kuitun onset-vs-diagnosis shift move
estimates as much as exposure error does; neither is touched by better sensing.
\end{itemize}

\vspace{1.5mm}
\textbf{Research direction.} Four weeks ago the sensing literature was mapping its failure envelope; since then it has
moved to instrument physics, to how much its own validation flatters it, and this week to whether the spatial
contrast it is deployed to measure exceeds its calibration error --- the Gulf Coast answer is ``not yet''. The health
side keeps producing small slopes on modelled surfaces, now with particle number entering at national scale.
\textbf{Test for W51}: a low-cost network study reporting per-unit calibration uncertainty propagated into an
intra-urban contrast or a health estimate, or any UFP health analysis that states measured number ground truth.

\clearpage

"""
s = s[:i] + body + s[j:]
i = s.index(r"Period \textbf{29 November -- 5 December 2026}"); j = s.index(r"\end{keybox}", i)
s = s[:i] + r"""Period \textbf{6 -- 12 December 2026}, Sunday to Saturday, \textbf{seven daily issues},
\textbf{158 records}, \textbf{158 unique DOIs}, no record without a DOI. This rollup is
\textbf{aggregation only}: it re-reads \texttt{state/corpus/*.json}, \texttt{state/metrics.csv} and
\texttt{state/trials.json} over the period and \textbf{queries no literature API}; every record was gated by
\texttt{check\_dois.py} at daily-issue time. Tier mix \textbf{21 A, 63 B, 74 C}. The 6--10 December dailies were built
on the 11 December run, 11 December on the 12 December 05Z run, and 12 December and this rollup on the \textbf{21
December run}. Effect estimates are transcribed verbatim from the daily issues on heterogeneous contrasts and are
\textbf{not} meta-analysed; no within-family I$^2$ qualified this week. Abstracts remain the copyright of their
respective publishers.\par}
""" + s[j:]
# affil gap count
import re
na = 0
for d in range(6, 13):
    for p in json.load(open("state/corpus/2026-12-%02d.json" % d))["PAPERS"]:
        a = (p.get("affil") or "").strip().lower()
        if not a or a.startswith("not "): na += 1
s = s.replace("%NOAFF%", "%d (%d\\,\\%%)" % (na, round(100 * na / 158)))
open("build/w50/weekly.tex", "w").write(s); print("ok", len(s), "noaff", na)
