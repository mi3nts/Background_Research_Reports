# -*- coding: utf-8 -*-
"""Author build/weekly.tex for W52 (20-26 Dec 2026) from the W51 source (2026-12-28 run).
Numbers from _wkstats_1228_w52.py; captions in _wk_1228_w52_caps.py (checked against rendered figures)."""
import json
s = open("issues/weekly_2026-12-19.tex").read()
def rep(old, new):
    global s
    assert old in s, old[:70]; s = s.replace(old, new)
rep(r"\newcommand{\DIGESTDATE}{19 December 2026}", r"\newcommand{\DIGESTDATE}{26 December 2026}")
rep(r"\newcommand{\PERIODSTART}{13 December 2026}", r"\newcommand{\PERIODSTART}{20 December 2026}")
rep(r"\newcommand{\PERIODEND}{19 December 2026}", r"\newcommand{\PERIODEND}{26 December 2026}")
rep(r"\mbox{194 records pooled from 7 daily issues}", r"\mbox{151 records pooled from 7 daily issues}")
i = s.index(r"\begin{minipage}[t]{0.190\linewidth}\metric{194}"); j = s.index(r"\vspace{6mm}", i)
s = s[:i] + r"""\begin{minipage}[t]{0.190\linewidth}\metric{151}{RECORDS POOLED\\(151 UNIQUE DOIs)}{Deep}\end{minipage}\hfill
\begin{minipage}[t]{0.190\linewidth}\metric{37\%}{MEASUREMENT SIDE\\(56 RECORDS)}{Teal}\end{minipage}\hfill
\begin{minipage}[t]{0.190\linewidth}\metric{8}{LOW-COST SENSOR\\RECORDS (5\%)}{Sky}\end{minipage}\hfill
\begin{minipage}[t]{0.190\linewidth}\metric{35}{POOLED EFFECT\\ESTIMATES (35 WITH A CI)}{Amber}\end{minipage}\hfill
\begin{minipage}[t]{0.190\linewidth}\metric{15}{ABSTRACT-FREE\\(10\% OF WEEK)}{Clay}\end{minipage}

""" + s[j:]

T = json.load(open("state/trials.json"))
ntr = len([k for k, v in T.items() if isinstance(v, dict) and "title" in v]); nwin = len(T.get("windows", []))
TRIALS = (r"""\textbf{Trial watch.} Two windows cover the week. \textbf{21 December} (queried on the 22 December run):
ClinicalTrials.gov \texttt{LastUpdatePostDate} 0; Amass TrialCore 25 by write date, one new ---
\textbf{NCT07107009} ClimAIr (Malaga-led, 21-partner European federated-learning observational study of air
pollution, climate and asthma / allergic rhinitis, n$\approx$1906, not yet recruiting). \textbf{22--27 December}
(queried on this run): ClinicalTrials.gov returned one hit, \textbf{NCT08007493} (UZ Brussel; individual and external
urban exposome and cardiovascular-risk markers, observational, n=1250, recruiting from December 2026); Amass added
\textbf{NCT05048147} (NYU; community mobilisation for clean-cookstove uptake, household air pollution and
hypertension control, hybrid type-2, n=1280, active not recruiting), held for the first time although registered in
2021. None of the three is a new interventional registration with a PM endpoint, so \texttt{analyze\_endpoints} was not
run. \texttt{trials.json} holds \textbf{%d trials} over %d query windows.""" % (ntr, nwin))

i = s.index("% -------------------------------------------------------------- week in one box")
j = s.index("% -------------------------------------------------------------- digest")
SEC = lambda t, r=r"\vspace{2.5mm}": "\\section*{\\sffamily\\bfseries\\color{Deep}%s}\n\\vspace{-1.5mm}{\\color{Teal}\\rule{\\linewidth}{1.1pt}}%s\n\n" % (t, r)
BRK = "\\par\\vskip 0pt plus 14\\baselineskip\\penalty-200\\vskip 0pt plus -14\\baselineskip\n"
CAP = {}
exec(open("_wk_1228_w52_caps.py", encoding="utf-8").read(), {"CAP": CAP})
body = "% -------------------------------------------------------------- week in one box\n" + SEC("The week in one paragraph") + r"""\begin{keybox}
{\sffamily\bfseries\small\color{Deep}The week tested whether exposure products and their corrections transfer to
places they were not fitted on, and mostly they do not. GEOS-CF PM$_{2.5}$ downscaled to 1\,km across Africa falls to
$r$ 0.55 ($R^2$ 0.25) in withheld cities; a learned GEOS-CF composition correction lifts sulfate rank correlation from
0.61 to 0.86 across 22 SPARTAN airsheds but elemental carbon does not carry between regions; a 90-node low-cost
network in Colombia gains 26--66\,\% in test RMSE from bias correction and loses 49\,\% in next-day forecast skill at
one town; and on the Mpumalanga Highveld only 7 of 30 PM$_{2.5}$ station-years are complete enough to validate
anything. On the health side, Medicare (55.1 M beneficiaries) gives next-year mortality OR 1.079 (1.077--1.082) per
10\,$\mu$g/m$^3$ on a modelled surface.}\\[1.4mm]
\footnotesize
\textbf{Scale.} \textbf{151 records} over seven issues on daily totals 8, 21, 36, 36, 34, 8 and 8, against 194 in W51
(13--19 December) and 158 in W50. The Christmas and Boxing Day issues (25 and 26 December) carry 8 each: PubMed
deposited 3 health records on each day and Europe PMC none on the 26th. \textbf{All ten subtopics populated} for the
fourteenth week running. The 20 and 21 December dailies were built on the 21 and 22 December runs; 22--26 December
were backfilled on the 28 December run after the scheduled runs of 23--27 December did not complete.

\textbf{The measurement side fell to 37\,\%} (56 records): \textit{Exposure assessment \& modelling} 50 $\rightarrow$
\textbf{36}, \textit{Sensing} 30 $\rightarrow$ 20. Share series 36 (W49), 37 (W50), 41 (W51), \textbf{37\,\%}.

\textbf{Health side.} \textit{Reproductive} 5 $\rightarrow$ \textbf{9}, \textit{Neuro / mental health} 11
$\rightarrow$ 13, \textit{Mechanistic} 11 $\rightarrow$ 13, \textit{Cardiovascular} 12 $\rightarrow$ 11,
\textit{Other clinical} 9 $\rightarrow$ 8, \textit{Burden, policy \& mitigation} 25 $\rightarrow$ 21,
\textit{Respiratory} 16 $\rightarrow$ 10 and \textit{Occupational \& indoor} 25 $\rightarrow$ \textbf{10}.

\textbf{Estimates: 35, every one with an interval} (fourteenth complete week), one per 4.3 records against one per
3.8 in W51. 30 on ratio scales (OR 14, HR 11, RR 2, aRR 2, PR 1) and 5 on difference scales ($\beta$ 3, grams 2).

\textbf{Abstract gap 15 of 151 (10\,\%)}, from 11\,\% in W51. \textbf{Tier mix 15 A, 73 B, 63 C} --- tier A at
\textbf{10\,\%} (12\,\% in W51).
\end{keybox}

\clearpage

% -------------------------------------------------------------- trend
""" + SEC("Subtopic trend and inflection") + r"""\noindent\includegraphics[width=\linewidth]{\FIGDIR/w1_subtopic_trend.png}
\figcap{Per-issue subtopic counts for the six largest bands from \texttt{state/metrics.csv}, seven issues, daily
totals 8, 21, 36, 36, 34, 8 and 8 (bars, right axis). \textit{Exposure} peaks at 14 on Wednesday 23 December,
\textit{Sensing} at 8 on Thursday 24 December, \textit{Neuro / mental health} at 7 on Tuesday 22 December (the
\textit{Alzheimer's \& Dementia} conference-supplement abstracts). Sunday 20 December and the two holiday issues are the
minima.}

\footnotesize
\textbf{Contracting.} \textit{Occupational \& indoor} 25 $\rightarrow$ \textbf{10}: last week's school-PurpleAir,
garment-factory and moss-bag records had no successor, and the week's occupational content is a Deruta ceramic
workshop PM$_{10}$/\textit{Drosophila} pilot, Selangor night-market workers and the HEATS bedroom-sensing protocol.
\textit{Exposure} 50 $\rightarrow$ 36 and \textit{Respiratory} 16 $\rightarrow$ 10 also fell back from W51 peaks.

\textbf{Expanding.} \textit{Reproductive \& developmental} 5 $\rightarrow$ \textbf{9}: Fujian SGA (OR 1.018 per
1\,$\mu$g/m$^3$ over pregnancy), Korean PTB/LBW, the Guangzhou NEC case-control preprint, Callao PM$_{10}$ element
mixtures and birth weight ($-$20.8\,g, $-$40.0 to $-$1.6, V--Zn factor in the second trimester), and the Nanjing
preconception-thyroid dual cohort (OR 1.161, 1.031--1.307, first preconception month). \textit{Neuro} 11
$\rightarrow$ 13, largely from five \textit{Alzheimer's \& Dementia} supplement abstracts (KHANDLE/STAR wildfire
PM$_{0.1}$, ASPREE sex-specific dementia, South London hippocampal subfields).

\vspace{1.2mm}
\textbf{The inflection worth naming.} \textbf{Out-of-sample transfer is now the reported failure mode} (four tier-A
exposure or sensing records: the Africa downscaling, SPARTAN composition, the Colombian AIoT network and the Japan
LightGBM back-cast). W51 scored products against truth where truth exists; W52 asks what happens where it does not.
The answers are consistent: a correction learned from monitors improves in-sample error a great deal (Africa MAE
16.9 $\rightarrow$ 4.8\,$\mu$g/m$^3$; Colombia test RMSE $-$26 to $-$66\,\%) and transfers poorly (city-withheld
$R^2$ 0.25; forecast error $+$49\,\% at Algarrobo, where node--station $r$ is 0.11). Japan's reconstruction holds up
($r$ 0.929, bias $-$3\,\%) only because kriged SPM monitors stay in the predictor set --- its skill collapses without
them. GOES-16 dust products flag 9\,\% of elevated PM$_{\mathrm{coarse}}$ hours, and over 90\,\% of satellite plumes
sit more than 10\,km from any coarse monitor. \textbf{The shared weakness}: every one of these validations uses the same
sparse regulatory networks that the products were tuned on, so the transfer error in the least-monitored places is
estimated from the best-monitored ones.

\vspace{1.2mm}
\textbf{The standing test} (set in W51: a health estimate re-computed on a corrected or audited exposure surface and
compared with the uncorrected one, or a low-cost-sensor health study reporting sensor make, co-location and humidity
correction with its slope) \textbf{was not met.} The week's health slopes with low-cost or personal exposure are nil;
the nearest objects are the UK Biobank constituent analysis (EMEP4UK-WRF time-varying surfaces, no comparison
surface) and the Nanjing cohort, both on modelled exposure.

\vspace{1mm}
\begin{center}\includegraphics[width=0.74\linewidth]{\FIGDIR/f2a_architecture.png}\end{center}\vspace{-3mm}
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
\textbf{Exposure basis (x1).} 8 of 151 records rest on a low-cost sensor or network (5\,\%), against 13 (7\,\%) in W51
and 8 (5\,\%) in W50; two rest on a personal or mobile platform (the HEATS wearable protocol and the Flanders
participatory mobile black-carbon record, metadata only). The sensor records are the AMT gas-sensor ML calibration
(Cyprus), the Malang limestone-kiln station, the Ribeir\~ao Preto forest-fragment pair, the Douala OC-300 campaigns,
the 90-node Colombian AIoT network, an ESP32 purifier prototype, and two metadata-only records (Clarity Node-S in a
dust-affected city; a Navarra indoor apportionment) --- \emph{none carries a health outcome}. On the health side, where
a basis is recoverable (n=75), \textbf{48\,\% measured, 47\,\% modelled or satellite-fused, 5\,\% proxy}, against
45/44/11 in W51 and the October baseline of 36/42/22. The measured share is held up by laboratory and toxicology
exposures (magnetite nanoparticles, diesel exhaust, gestational PM$_{2.5}$ in rodents); every cohort of the week
(Medicare, UK Biobank twice, the pooled Chinese cohorts, Nanjing, Fujian, ASPREE) is modelled.

\vspace{1.5mm}
\textbf{Increments and precision (x2).} Of the 30 ratio estimates, 12 are per 1\,$\mu$g/m$^3$ or unit, 6 per IQR or
SD, 6 per 10\,$\mu$g/m$^3$, 5 categorical contrasts and \textbf{1 ``increment not recorded''} (the Nanjing
preconception OR) --- 3\,\%, against 14\,\% in W51, the best recording rate since the class was introduced. 26 of 30
exclude the null. The Egger intercept is \textbf{2.84 (SE 1.95, n=30, p=0.15)}, against 2.88 (SE 0.51, n=42) in W51:
the point estimate is unchanged but the interval now spans zero, because the week's precise estimates (Medicare, the
pooled Chinese cohorts, Fujian) sit beside a handful of very wide small-sample ones (NEC black carbon OR 4.7,
1.09--20.3; MADRES OR 2.41 per 1.70\,$\mu$g/m$^3$; Selangor PR 2.2). The 30 come from 19 sources with nested sets up
to 3, so the intercept is descriptive. The funnel is \textbf{not} a pooled estimate.

\vspace{1.5mm}
\textbf{Within-family heterogeneity.} Two pairs share metric, increment and endpoint family across independent
samples. \textbf{Incident cardiovascular disease, HR per 1\,$\mu$g/m$^3$}: pooled Chinese cohorts (heart disease) 1.014
(1.011--1.016) and the 343k heart-failure cohort 1.034 (1.009--1.059); inverse-variance fixed-effect 1.014, Cochran's
Q 2.48 (1 df), \textbf{I$^2$ 60\,\%}. \textbf{Incident dementia, HR per 1\,$\mu$g/m$^3$}: ASPREE women 1.07
(1.01--1.14) and the 12-study preprint meta-analysis 1.03 (1.02--1.05); Q 1.44, \textbf{I$^2$ 31\,\%}. With two
estimates each, differing endpoints (heart disease vs heart failure) and a sex-restricted sample, both I$^2$ values
are illustrative, not evidence of true heterogeneity. The Medicare subgroup ORs (AMI 1.136, asthma 1.101) share one
sample and are not a family.

\vspace{4mm}

% -------------------------------------------------------------- venues + trials
""" + BRK + SEC("Venues, groups, trial watch, and what the pipeline did") + r"""\footnotesize
\textbf{Venues.} \textbf{Research Square} leads again at \textbf{9}, then \textit{Environment International} 6,
\textit{Alzheimer's \& Dementia}, \textit{Atmosphere} and \textit{J Environ Sci (China)} 5 each, \textit{Environ Sci
Technol} and \textit{Environment \& Health} 4 each; five records (EGUsphere and similar OpenAlex preprints) carry no
venue. \textit{J Environ Sci (China)} deposited an issue on 24 December (eleven PM records screened in one day).

\vspace{1.5mm}
\textbf{Recurring groups} (\texttt{affil} now filled on all but six records). \textbf{Chinese Academy of Sciences}
recurs four times as first or last institution (RH--PM visibility thresholds; magnetite nanoparticles from power and
steel plants; Himalayan airship black-carbon profiles; the CTM--CNN Yangtze River Delta forecast), \textbf{Universitas
Indonesia} three times (Central and DKI Jakarta PM$_{2.5}$ series; nasal epithelial cultures), and \textbf{China Jiliang
University} and \textbf{NUIST} twice each on the eastern-China black-carbon records. \textbf{King's College London}
(boreal-soil combustion metals; South London dementia cohort), \textbf{USC} and \textbf{Harvard} appear twice each on
unrelated work. UK Biobank recurs twice as a cohort (metabolomic MACE; constituent multimorbidity).

\vspace{1.5mm}
""" + TRIALS + r"""

\vspace{1.5mm}
\textbf{What the harvesting legs did.} For 22--26 December: \textbf{PubMed E-utilities} health 11, 10, 22, 3, 3;
\textbf{Europe PMC} 38, 31, 23, 20, 0; \textbf{Crossref-by-ISSN} 44, 42, 32, 23, 21 (run serially in ISSN slices, no
429); the \textbf{PubMed connector} (EDAT 22--27 December, 42 PMIDs) appended 2, 4, 4, 0, 0; the \textbf{OpenAlex
publication-date leg} appended 24, 23, 13, 7, 4 after the off-topic title screen. Cross-day assignment removed 9, 12 and
16 earlier-day duplicates on 23--25 December. \textbf{arXiv} had nothing in window; the OpenAlex created-date harvester
still returns 403. \textbf{bioRxiv/medRxiv, alphaXiv, Wiley Scholar Gateway, Consensus, Scite} and the scholar\_mcp /
paper-search cross-checks were not run. Two records were held at the DOI gate because their DOIs do not yet resolve (the
Zakarpattia open sensor-network paper; an incense-smoke ocular record). Build defects: pdflatex stopped on $\varepsilon$
and subscript digits in harvested titles (mapped per day in \texttt{\_src.py}, still not central); design labels outside
\texttt{plots.py}'s \texttt{design\_group} abort the build; Cameroon and Ukraine were added to the geography map.

\vspace{2mm}
% -------------------------------------------------------------- gaps
""" + SEC("Open gaps") + r"""\footnotesize
\begin{itemize}
\item \textbf{Transfer error without independent truth.} Every out-of-sample test this week holds out monitors from the
same sparse network that trained the product. A transfer test against an independent dense network (low-cost or
filter) in an unmonitored region is the missing object.

\item \textbf{Low-cost networks without co-location.} The Colombian network was benchmarked against official stations
that are not co-located; Douala's OC-300 and the Malang station report uncorrected optical mass. Humidity correction is
absent from all eight sensor records.

\item \textbf{Composition carries the cohort signals.} Sulfate and BC (UK Biobank multimorbidity), organic matter and BC
(Nanjing thyroid), V--Zn (Callao) and magnetite (oxidative potential) --- none measurable by an optical mass sensor.

\item \textbf{Steep small-sample slopes.} NEC black carbon OR 4.7 per 1\,$\mu$g/m$^3$ and MADRES OR 2.41 per
1.70\,$\mu$g/m$^3$ sit inside their exposure products' error; neither abstract reports exposure uncertainty.
\end{itemize}

\vspace{1.5mm}
\textbf{Research direction.} December's exposure literature moved from auditing products (W51) to measuring how badly
their corrections travel (W52). Both point at the same lever --- more independent ground truth in the places products
are worst --- which is the case for distributed low-cost networks, provided they are co-located and humidity-corrected
well enough to serve as truth rather than as another product to correct. The health side keeps scaling on modelled
surfaces with tight, small slopes, and the increment-recording rate is now high enough (29 of 30) for the funnel to be
read by class. \textbf{Test for W53}: an exposure model or correction validated against an independent (non-regulatory)
network in a held-out region, or a health estimate whose exposure error is propagated from such a validation.

\clearpage

"""
s = s[:i] + body + s[j:]
i = s.index(r"Period \textbf{13 -- 19 December 2026}"); j = s.index(r"\end{keybox}", i)
s = s[:i] + r"""Period \textbf{20 -- 26 December 2026}, Sunday to Saturday, \textbf{seven daily issues},
\textbf{151 records}, \textbf{151 unique DOIs}, no record without a DOI. This rollup is
\textbf{aggregation only}: it re-reads \texttt{state/corpus/*.json}, \texttt{state/metrics.csv} and
\texttt{state/trials.json} over the period and \textbf{queries no literature API}; every record was gated by
\texttt{check\_dois.py} at daily-issue time. Tier mix \textbf{15 A, 73 B, 63 C}. The 20 and 21 December dailies were
built on the 21 and 22 December runs; 22--26 December and this rollup on the \textbf{28 December run}. Effect estimates
are transcribed verbatim from the daily issues on heterogeneous contrasts and are \textbf{not} meta-analysed; the two
I$^2$ values quoted are two-estimate illustrations. Abstracts remain the copyright of their respective publishers.\par}
""" + s[j:]
open("build/weekly_w52.tex", "w").write(s); print("ok", len(s))
