# -*- coding: utf-8 -*-
"""Author build/weekly.tex for W49 (29 Nov - 5 Dec 2026) from the W48 source (2026-12-11 run).
Numbers from _wkstats_1211.py; captions in _wk_1211_caps.py (checked against rendered figures)."""
import json
s = open("issues/weekly_2026-11-28.tex").read()
def rep(old, new):
    global s
    assert old in s, old[:70]; s = s.replace(old, new)
rep(r"\newcommand{\DIGESTDATE}{28 November 2026}", r"\newcommand{\DIGESTDATE}{5 December 2026}")
rep(r"\newcommand{\PERIODSTART}{22 November 2026}", r"\newcommand{\PERIODSTART}{29 November 2026}")
rep(r"\newcommand{\PERIODEND}{28 November 2026}", r"\newcommand{\PERIODEND}{5 December 2026}")
rep(r"\mbox{151 records pooled from 7 daily issues}", r"\mbox{220 records pooled from 7 daily issues}")
i = s.index(r"\begin{minipage}[t]{0.190\linewidth}\metric{151}"); j = s.index(r"\vspace{6mm}", i)
s = s[:i] + r"""\begin{minipage}[t]{0.190\linewidth}\metric{220}{RECORDS POOLED\\(220 UNIQUE DOIs)}{Deep}\end{minipage}\hfill
\begin{minipage}[t]{0.190\linewidth}\metric{36\%}{MEASUREMENT SIDE\\(80 RECORDS)}{Teal}\end{minipage}\hfill
\begin{minipage}[t]{0.190\linewidth}\metric{18}{LOW-COST SENSOR\\RECORDS (8\%)}{Sky}\end{minipage}\hfill
\begin{minipage}[t]{0.190\linewidth}\metric{47}{POOLED EFFECT\\ESTIMATES (47 WITH A CI)}{Amber}\end{minipage}\hfill
\begin{minipage}[t]{0.190\linewidth}\metric{31}{ABSTRACT-FREE\\(14\% OF WEEK)}{Clay}\end{minipage}

""" + s[j:]

T = json.load(open("state/trials.json"))
ntr = len([k for k, v in T.items() if isinstance(v, dict) and "title" in v]); nwin = len(T.get("windows", []))
TRIALS = (r"""\textbf{Trial watch.} Two windows touched the week. \textbf{24--30 November} (ClinicalTrials.gov
\texttt{LastUpdatePostDate} 3 hits; Amass TrialCore 25) added four, reported in W48: NCT07462715 Statins Against
Bushfire Smoke, NCT05953233 classroom HEPA, NCT07670117 HAIQU and NCT07523659. \textbf{1--11 December}
(ClinicalTrials.gov 8 hits; Amass TrialCore 25 by last update) added \textbf{five}: \textbf{NCT07966608} EXPAIR
(IRD, Cotonou; cluster-randomised personalised air-pollution alerts plus therapeutic education and filtering masks
for 522 asthmatic adolescents in the A4A cohort, not yet recruiting); \textbf{NCT07261423} PIKAS (University of
Pittsburgh; EPA-AQI vs commercial-AQI information in children's asthma action plans, n=351, recruiting);
\textbf{NCT07815652} (University of Colorado Denver; stepped-wedge DIY box-fan air cleaners in San Luis Valley and
West Denver, n=550, indoor PM and biomarkers); \textbf{KCT0012329} (Ulsan University Hospital; school and home
fine-dust education, ventilation and purifier maintenance, n=1,350); and \textbf{NCT07975123} (three-centre
retrospective cohort of air pollution and pulmonary-hypertension prognosis at different altitudes, n=920,
completed). INTERLUNG (NCT07540000, Bhaktapur) is carried. Three of the five new registrations test
\emph{information} (alerts, AQI choice, education) rather than exposure reduction; none states a measured
personal-exposure endpoint in its summary. \texttt{trials.json} holds \textbf{%d trials} over %d query windows;
\texttt{analyze\_endpoints} was not run.""" % (ntr, nwin))

i = s.index("% -------------------------------------------------------------- week in one box")
j = s.index("% -------------------------------------------------------------- digest")
SEC = lambda t, r=r"\vspace{2.5mm}": "\\section*{\\sffamily\\bfseries\\color{Deep}%s}\n\\vspace{-1.5mm}{\\color{Teal}\\rule{\\linewidth}{1.1pt}}%s\n\n" % (t, r)
BRK = "\\par\\vskip 0pt plus 14\\baselineskip\\penalty-200\\vskip 0pt plus -14\\baselineskip\n"
CAP = dict(F2A="F2A", F1="F1", F3="F3", F6="F6", F4="F4", FO1="FO1", FO2="FO2", FO3="")
exec(open("_wk_1211_caps.py", encoding="utf-8").read(), {"CAP": CAP})
body = "% -------------------------------------------------------------- week in one box\n" + SEC("The week in one paragraph") + r"""\begin{keybox}
{\sffamily\bfseries\small\color{Deep}Low-cost sensors came back in number and turned to validation. 18 records rest
on a sensor or sensor network, against 5 last week and 15 in the whole of October; Sensing rose from 21 to 37. The
best of them measure their own optimism: 26 Lagos sensors lose a quarter of their predictive $R^2$ (0.79--0.80
$\rightarrow$ 0.56) when whole sites are held out, and a Mie plus $\kappa$-K\"ohler forward model shows a single
collocation factor transferred across months leaves four of five undried optical designs $-53$ to $+68$\,\% biased.
Two health analyses (Kampala, Lagos) now draw exposure from AirQo networks --- neither yet as a slope with an
interval.}\\[1.4mm]
\footnotesize
\textbf{Scale.} \textbf{220 records} over seven issues on daily totals of 2, 44, \textbf{54}, 40, 22, 35 and 23 ---
the largest of the last seven weeks (151, 145, 157, 151, 135, 119 before it), lifted by the
OpenAlex publication-date leg added on 4 December. \textbf{All ten subtopics populated} for the eleventh week
running.

\textbf{The measurement side held at 36\,\%} (80 records): \textit{Exposure assessment \& modelling} 33
$\rightarrow$ \textbf{43}, \textit{Sensing} 21 $\rightarrow$ \textbf{37}. Share series 37, 40, 39, 38, 36,
\textbf{36\,\%}.

\textbf{Every band but cardiovascular grew.} \textit{Burden, policy \& mitigation} 18 $\rightarrow$ \textbf{33},
\textit{Neuro / mental health} 3 $\rightarrow$ \textbf{15}, \textit{Occupational \& indoor} 20 $\rightarrow$ 25,
\textit{Mechanistic} 14 $\rightarrow$ 18, \textit{Respiratory} 11 $\rightarrow$ 14, \textit{Other clinical} 10
$\rightarrow$ 13, \textit{Reproductive} 8 $\rightarrow$ 11; \textit{Cardiovascular} 13 $\rightarrow$ 11.

\textbf{Estimates: 47, every one with an interval} (eleventh complete week), one per 4.7 records against one per 3.3
last week. 32 on ratio scales (OR 16, HR 7, aOR 4, RR 4, PR 1) and 15 on difference scales (\% change 7, $z$-score 2,
grams 2, rDNA copies 2, WQS $\beta$ 1, cognition SD 1).

\textbf{Abstract gap 31 of 220 (14\,\%)}, from 16\,\%. \textbf{Tier mix 22 A, 99 B, 99 C} --- tier A at
\textbf{10\,\%}, unchanged.
\end{keybox}

\clearpage

% -------------------------------------------------------------- trend
""" + SEC("Subtopic trend and inflection") + r"""\noindent\includegraphics[width=\linewidth]{\FIGDIR/w1_subtopic_trend.png}
\figcap{Per-issue subtopic counts across the week from \texttt{state/metrics.csv}, seven issues, daily totals 2, 44,
54, 40, 22, 35 and 23. Tuesday 1 December's 54 is the week's maximum and Sunday 29 November's 2 its minimum (a
holiday-weekend Sunday with almost nothing entered). 29 November was built on the 1 December 02Z run, 30 November--3
December on the 4 December run, and \textbf{4--5 December and this rollup on the 11 December run} (no scheduled run
completed between 4 and 11 December).}

\footnotesize
\textbf{Expanding.} \textit{Neuro / mental health} 3 $\rightarrow$ \textbf{15}: LASI/LASI-DAD (61,678 Indian adults;
total outdoor plus household PM$_{2.5}$ per SD of 61\,$\mu$g/m$^3$ lowers general cognition by 0.04 SD, 0.03--0.05,
about two years of ageing), Medicare Alzheimer disease and dementia under three causal estimators, the Emory Healthy
Brain Study component mixture, and a 22-study, 3.6-million-participant sleep meta-analysis (OR 1.43, 1.25--1.64, per
10\,$\mu$g/m$^3$). \textit{Burden} 18 $\rightarrow$ 33, mostly modelling: global landscape-fire smoke to 2100 (SSP3-7.0,
5.52 million attributable deaths a year), the Westchester mobile-monitoring health-impact framework, and US prenatal
PM$_{2.5}$ falling from 12.82 to 8.45\,$\mu$g/m$^3$ while the wildfire share doubled (3.71 to 8.19\,\%).

\vspace{1.2mm}
\textbf{Contracting.} \textit{Cardiovascular \& metabolic} 13 $\rightarrow$ 11, but carrying the week's best-designed
biomarker cohort: Whitehall II, 7,240 participants with up to three hs-cTnI measures over 16 years, +5.6\,\%
(0.2--11.4) troponin per 5\,$\mu$g/m$^3$ PM$_{2.5}$.

\vspace{1.2mm}
\textbf{The inflection worth naming.} \textbf{Low-cost sensing returned at scale, and with honest validation} (5
$\rightarrow$ 18 records; Sensing 21 $\rightarrow$ 37; two sensor co-location designs). The Lagos network
(\textit{Climate}; 26 corrected sensors, 2023--2026) reports leave-one-site-out skill as the headline (QRF RMSE
10.5\,$\mu$g/m$^3$, $R^2$ 0.56; 0.25--0.31 outside the Harmattan). The forward model (Research Square) puts numbers on why: undried optical sensors with one transferred collocation factor sit $-53$ to
$+68$\,\% out of sample and classify 45--87\,\% of days correctly against 82--94\,\% for a dried nephelometer. SPARTAN
robotic weighing (2,442 filters, 24 sites) measures residual filter water at 35\,\% RH, 2.06\,\% of mass on average
but 16.5\,\% for high-growth aerosol, the floor under any gravimetric reference a sensor is calibrated to. IIT Kanpur
reproduces PMF source contributions from sensor-measurable inputs (elemental Spearman 0.73--0.83), Brisbane offices
separate infiltration from indoor generation with paired sensors (daily $F_\mathrm{inf}$ 0.08--0.54), and Catania
puts six nodes behind a green fa\c{c}ade. \textbf{The shared weakness}: the West African deployments (PurpleAir in
Benin City at 99\,\% RH with no humidity correction; a handheld AQM-09 at three Khyber Pakhtunkhwa construction
sites) still publish uncorrected optical numbers, and two IoT prototypes report $R^2$ 0.999 --- a sign of
evaluation on the training data.

\vspace{1.2mm}
\textbf{Last week's test} (a published RH- or composition-dependent correction for a low-cost optical sensor with a
co-located reference, or any health estimate whose exposure comes from a corrected sensor network) \textbf{was met
in part on both arms.} The forward model is RH- and composition-dependent and benchmarked against a dried
nephelometer, but it is a simulation, not a field correction. Kampala (89,253 respiratory cases, spatio-temporal GAMs on
AirQo PM$_{2.5}$) and Lagos Mainland (allergic morbidity against AirQo Binos) are health analyses on calibrated African sensor networks, but Kampala reports only a nonlinear smooth (edf 4.52, $p$=0.019) and
Lagos an ecological description; no slope with an interval.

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
\noindent\includegraphics[width=\linewidth]{\FIGDIR/f4_heatmap.png}
\figcap{""" + CAP["F4"] + r"""}

\vspace{4mm}

% -------------------------------------------------------------- exposure basis and funnel
""" + BRK + SEC("Exposure basis and the effect funnel") + r"""\footnotesize
\textbf{Exposure basis (x1).} 18 of 220 records rest on a low-cost sensor or network (8\,\%), against 5 (3\,\%) last
week and 15 of 523 (3\,\%) in October; 3 rest on a personal or wearable monitor (ECHO New York pregnancies, artificial-stone
workers' fit-testing, a metadata-only diesel-worker study) and 38 on reference or regulatory monitors. On the health
side, where a basis is recoverable (n=124), \textbf{52\,\% measured, 40\,\% modelled or satellite-fused, 8\,\% proxy},
against 46/48/6 last week and the October baseline of 36/42/22. Measured exposure gained because the week's
time-series and case-crossover studies (Kuwait radon progeny, Xinjiang influenza, Giresun pulmonary embolism, Lanzhou
mumps, Korea pollen) use station data; the long-term cohorts (NIH-AARP, Medicare, Sister Study, LASI, Whitehall II,
PIAMA, the Swedish registers) remain on modelled surfaces. \emph{None of the 47 estimates rests on a low-cost sensor
exposure}; the two AirQo health analyses report none.

\vspace{1.5mm}
\textbf{Increments and precision (x2).} Of the 32 ratio estimates, 11 are per IQR or SD, 6 per 10\,$\mu$g/m$^3$,
6 categorical contrasts, and \textbf{9 are classed ``increment not recorded''} --- 28\,\%, against 24\,\% last week.
Of these, the Xinjiang influenza ORs are per 100\,$\mu$g/m$^3$ and the two Sister Study smoke-day HRs per 21 smoke
days (no class for either); Giresun, Qingdao, the Portuguese CKD cohort and the 34-country DHS analysis state none.
28 of 32 exclude the null. The Egger intercept is \textbf{2.62 (SE 0.63, n=32)}, against 2.60 (SE 1.12, n=38) last
week: the same small-study asymmetry, now estimated more tightly. The 32 come from 20 sources with nested sets of
2--3, so the intercept is descriptive. The funnel is \textbf{not} a pooled estimate: increments, contrasts and
endpoints differ, and many estimates share a sample.

\vspace{1.5mm}
\textbf{Within-family heterogeneity.} \textbf{No family qualifies, and no I$^2$ is reported.} The only repeated
endpoint across independent studies is adverse birth outcome (Yunnan twin preterm birth OR 1.81 per IQR; Maryland
birthweight per 1\,$\mu$g/m$^3$; Swedish grandmaternal exposure) --- different scales, increments and generations.
Lung cancer appears twice inside one cohort (NIH-AARP squamous: sulfate HR 1.15, 1.04--1.27; black carbon 1.09,
1.01--1.17), which is a within-study contrast of components, not heterogeneity.

\vspace{4mm}

% -------------------------------------------------------------- venues + trials
""" + BRK + SEC("Venues, groups, trial watch, and what the pipeline did") + r"""\footnotesize
\textbf{Venues.} \textit{Atmospheric Environment} leads at \textbf{14}, then Research Square \textbf{13},
\textit{Atmos Chem Phys} and \textit{Environ Health Perspect} 7 each, \textit{J Environ Sci (China)} 6,
\textit{Scientific Reports}, \textit{Atmosphere} and \textit{Environ Pollut} 5 each. Research Square again carried
the most sensing-relevant preprints (the forward model, the response-kernel calibration theory, the Bengaluru
air-quality Markov decomposition).

\vspace{1.5mm}
\textbf{Recurring groups.} The \texttt{affil} field is empty or ``not stated'' for 72 of 220 records (33\,\%),
mostly Crossref deposits without affiliations. \textbf{Two clusters reach three records.}
\textbf{Rajamangala University of Technology Lanna} (Thailand): the optical-sensor forward model, a Monte Carlo
uncertainty budget for the US filter-based PM$_{2.5}$ reference method at 9\,$\mu$g/m$^3$ (24-h expanded uncertainty
6.1\,\%) and the response-kernel theory of mass calibration --- one programme on what a PM mass number means, from
reference method to sensor, all single-group and two of three preprints. \textbf{Queensland University of
Technology}: Brisbane office infiltration with paired sensors, a classroom indoor-air roadmap for the Indo-Gangetic
Plain and a spatial regression-discontinuity at China's Qinling--Huaihe heating line --- no shared theme beyond the
group. Fudan University (East China Sea organic aerosol; EESI-TOF-MS on cooking aerosol) recurs on chemistry. Scite
counts were not retrieved; for records days old they would be uninformative.

\vspace{1.5mm}
""" + TRIALS + r"""

\vspace{1.5mm}
\textbf{What the harvesting legs did.} \textbf{PubMed E-utilities} health 2--37/day (2 on Saturday 5 December);
\textbf{Europe PMC} 5--55/day; \textbf{Crossref-by-ISSN} 32--61/day; the \textbf{PubMed connector} (EDAT 30
November--3 December, 80 PMIDs; 4--10 December, 90 PMIDs) appended 1--9/day. The \textbf{OpenAlex publication-date
leg} (public API with the filter the connector accepts) was added on 4 December and appended 10--31 records/day after
an off-topic title screen --- most of this week's growth. Cross-day candidate sets removed 16--22 earlier-day
duplicates per day. \textbf{arXiv} had nothing in window; the OpenAlex created-date harvester still returns 403.
\textbf{medRxiv} (epidemiology category) was queried once on the 11 December run and appears truncated (30 preprints
for 4--10 December). \textbf{Wiley Scholar Gateway, Consensus, Scite} and the scholar\_mcp cross-checks were not run.
Build defects: the OpenAlex leg attached a preprint's PMID to a journal DOI twice (1 and 8 December; PMIDs blanked);
a Greek $\mu$ in a harvested title stopped pdflatex (now mapped in \texttt{\_src.py}); \texttt{plots.py} still aborts on
unknown design labels and leaves Kabul and Craiova unmapped.

\vspace{2mm}
% -------------------------------------------------------------- gaps
""" + SEC("Open gaps") + r"""\footnotesize
\begin{itemize}
\item \textbf{Sensor health estimates without slopes.} Kampala and Lagos put calibrated low-cost networks under health
analyses for the first time, but neither yields a concentration--response estimate with an interval. A per-10\,$\mu$g/m$^3$
estimate on a site-held-out sensor surface is the missing object.

\item \textbf{Validation reporting.} Lagos shows random splits inflate $R^2$ by about 0.24; two IoT prototypes this week
report $R^2$ 0.999. Site- or period-held-out skill should be the default reported number.

\item \textbf{Composition beyond mass.} Particle-bound radon progeny (Kuwait), PM$_{2.5}$ sulfate and black carbon
(NIH-AARP squamous carcinoma), and filter-bound water (SPARTAN) all act through quantities an optical mass sensor
cannot see.

\item \textbf{Trials test information, not exposure.} Three of five new registrations (EXPAIR, PIKAS, KCT0012329)
intervene on alerts and education; only the Colorado DIY air-cleaner trial measures indoor PM as an outcome.

\item \textbf{Increment classes.} 28\,\% of ratio estimates carry no recorded increment; per-5, per-100\,$\mu$g/m$^3$ and
smoke-day contrasts have no class in x2.
\end{itemize}

\vspace{1.5mm}
\textbf{Research direction.} Over three weeks the sensing literature has moved from mapping its failure envelope, to
instrument physics, to quantifying how much its own validation flatters it --- and this week it began supplying
exposure to health analyses, in exactly the settings (Kampala, Lagos) where regulatory monitors are absent. The health
side keeps scaling on modelled surfaces with small slopes. \textbf{Test for W50}: a health estimate with a confidence
interval whose exposure comes from a corrected low-cost network validated site-held-out, or a field (not simulated)
RH correction published with co-located reference data.

\clearpage

"""
s = s[:i] + body + s[j:]
i = s.index(r"Period \textbf{22 -- 28 November 2026}"); j = s.index(r"\end{keybox}", i)
s = s[:i] + r"""Period \textbf{29 November -- 5 December 2026}, Sunday to Saturday, \textbf{seven daily issues},
\textbf{220 records}, \textbf{220 unique DOIs}, no record without a DOI. This rollup is
\textbf{aggregation only}: it re-reads \texttt{state/corpus/*.json}, \texttt{state/metrics.csv} and
\texttt{state/trials.json} over the period and \textbf{queries no literature API}; every record was gated by
\texttt{check\_dois.py} at daily-issue time. Tier mix \textbf{22 A, 99 B, 99 C}. The 29 November daily was built on
the 1 December run, 30 November--3 December on the 4 December run, and 4--5 December (with 6--10 December) and this
rollup on the \textbf{11 December run}. Effect estimates are transcribed verbatim from the daily issues on
heterogeneous contrasts and are \textbf{not} meta-analysed; no within-family I$^2$ qualified this week. Abstracts
remain the copyright of their respective publishers.\par}
""" + s[j:]
open("build/weekly.tex", "w").write(s); print("ok", len(s))
