# -*- coding: utf-8 -*-
"""Author build/weekly.tex for W48 (22-28 Nov 2026) from the W47 source (2026-12-01 run).
Numbers from _wkstats_1130.py; captions in _wk_1130_caps.py (checked against rendered figures)."""
import json
s = open("issues/weekly_2026-11-21.tex").read()
def rep(old, new):
    global s
    assert old in s, old[:70]; s = s.replace(old, new)
rep(r"\newcommand{\DIGESTDATE}{21 November 2026}", r"\newcommand{\DIGESTDATE}{28 November 2026}")
rep(r"\newcommand{\PERIODSTART}{15 November 2026}", r"\newcommand{\PERIODSTART}{22 November 2026}")
rep(r"\newcommand{\PERIODEND}{21 November 2026}", r"\newcommand{\PERIODEND}{28 November 2026}")
rep(r"\mbox{145 records pooled from 7 daily issues}", r"\mbox{151 records pooled from 7 daily issues}")
i = s.index(r"\begin{minipage}[t]{0.190\linewidth}\metric{145}"); j = s.index(r"\vspace{6mm}", i)
s = s[:i] + r"""\begin{minipage}[t]{0.190\linewidth}\metric{151}{RECORDS POOLED\\(151 UNIQUE DOIs)}{Deep}\end{minipage}\hfill
\begin{minipage}[t]{0.190\linewidth}\metric{36\%}{MEASUREMENT SIDE\\(54 RECORDS)}{Teal}\end{minipage}\hfill
\begin{minipage}[t]{0.190\linewidth}\metric{5}{LOW-COST SENSOR\\RECORDS (3\%)}{Sky}\end{minipage}\hfill
\begin{minipage}[t]{0.190\linewidth}\metric{46}{POOLED EFFECT\\ESTIMATES (46 WITH A CI)}{Amber}\end{minipage}\hfill
\begin{minipage}[t]{0.190\linewidth}\metric{24}{ABSTRACT-FREE\\(16\% OF WEEK)}{Clay}\end{minipage}

""" + s[j:]

T = json.load(open("state/trials.json"))
ntr = len([k for k, v in T.items() if isinstance(v, dict) and "title" in v]); nwin = len(T.get("windows", []))
TRIALS = (r"""\textbf{Trial watch.} Three windows touched the week: 22--23 November (0 new), 23--24 November (Amass TrialCore:
\textbf{NCT05198492} EP-PARTICLES, Medical University of Bia\l{}ystok, observational registry study of air pollution and
cardiovascular and renal outcomes) and \textbf{24--30 November} (ClinicalTrials.gov \texttt{LastUpdatePostDate} 3 hits;
Amass TrialCore 25 by last update), which added \textbf{four}: \textbf{NCT07462715} Statins Against Bushfire Smoke
(Menzies Institute, Phase 4, n=100; short- and long-term atorvastatin vs placebo with cross-over, order-randomised smoke
vs filtered-air exposure in healthy adults) --- the first registered \emph{pharmacological} countermeasure trial in the
register; \textbf{NCT05953233} School Inner City Air Study (classroom-randomised active vs sham HEPA cleaners, n=200,
viral exposure and infection); \textbf{NCT07670117} HAIQU (hospital aerosol biosensor plus building-management risk
software, n=850, acute respiratory infection); and \textbf{NCT07523659} (Shenyang and Shenzhen, climate, air pollution
and physical activity, observational, n=124). REACT (NCT07914010), carried, is now recruiting and gives each household a
PurpleAir indoor monitor from day 1. \texttt{trials.json} holds \textbf{%d trials} over %d query windows;
\texttt{analyze\_endpoints} was not run.""" % (ntr, nwin))

i = s.index("% -------------------------------------------------------------- week in one box")
j = s.index("% -------------------------------------------------------------- digest")
SEC = lambda t, r=r"\vspace{2.5mm}": "\\section*{\\sffamily\\bfseries\\color{Deep}%s}\n\\vspace{-1.5mm}{\\color{Teal}\\rule{\\linewidth}{1.1pt}}%s\n\n" % (t, r)
BRK = "\\par\\vskip 0pt plus 14\\baselineskip\\penalty-200\\vskip 0pt plus -14\\baselineskip\n"
CAP = dict(F2A="F2A", F1="F1", F3="F3", F6="F6", F4="F4", FO1="FO1", FO2="FO2", FO3="")
try:
    exec(open("_wk_1130_caps.py", encoding="utf-8").read(), {"CAP": CAP})
except FileNotFoundError:
    pass
body = "% -------------------------------------------------------------- week in one box\n" + SEC("The week in one paragraph") + r"""\begin{keybox}
{\sffamily\bfseries\small\color{Deep}The week turned to what a PM$_{2.5}$ number is made of. Sensing rose from 17 to 21
records and its tier-A count from two to four, nearly all of them on instrument physics rather than new deployments:
a PurpleAir's own housing heats the Plantower detection zone and dries the sample at high humidity; a free
city-level PM$_{2.5}$ feed for Luzon turned out to be 20 distinct series behind 40 names, median $r$ 0.15 against 13
reference stations; a 49-site calibrated network in Delhi found rural air about 20\,\% dirtier than urban air in every
month. On the health side the estimate count nearly doubled (25 $\rightarrow$ 46), the measured share of exposure fell
(59 $\rightarrow$ 46\,\%), and the week's one randomised trial --- the Justa cookstove stepped wedge --- was null on
inflammation by assignment.}\\[1.4mm]
\footnotesize
\textbf{Scale.} \textbf{151 records} over seven issues on daily totals of 10, 19, 28, \textbf{31}, 28, 23 and 12.
Against recent rollups: 151 after 145, 157, 151, 135, 119 and 123. \textbf{All ten subtopics populated} for the
tenth week running.

\textbf{The measurement side eased to 36\,\%} (54 records): \textit{Exposure assessment \& modelling} 38
$\rightarrow$ \textbf{33}, \textit{Sensing} 17 $\rightarrow$ \textbf{21}. Share series 39, 37, 40, 39, 38,
\textbf{36\,\%}.

\textbf{Burden and sensing grew; neuro and exposure fell back.} \textit{Burden, policy \& mitigation} 13
$\rightarrow$ \textbf{18}, \textit{Sensing} 17 $\rightarrow$ 21, \textit{Mechanistic} 11 $\rightarrow$ 14,
\textit{Respiratory} 9 $\rightarrow$ 11, \textit{Reproductive} 6 $\rightarrow$ 8, \textit{Cardiovascular} 12
$\rightarrow$ 13, \textit{Other clinical} 10 $\rightarrow$ 10; \textit{Occupational \& indoor} 22 $\rightarrow$ 20,
\textit{Exposure} 38 $\rightarrow$ 33, \textit{Neuro / mental health} 7 $\rightarrow$ \textbf{3}.

\textbf{Estimates: 46, every one with an interval} (tenth complete week at 100\,\%), one per 3.3 records against one
per 5.8 last week. 38 on ratio scales (OR 12, HR 9, aHR 6, RR 5, aOR 4, aRR 2) and 8 on difference scales
(\% change 4, mmHg 3, Barthel points 1).

\textbf{Abstract gap 24 of 151 (16\,\%)}, down from 28\,\%. \textbf{Tier mix 15 A, 73 B, 63 C} --- tier A at
\textbf{10\,\%}, from 8\,\%.
\end{keybox}

\clearpage

% -------------------------------------------------------------- trend
""" + SEC("Subtopic trend and inflection") + r"""\noindent\includegraphics[width=\linewidth]{\FIGDIR/w1_subtopic_trend.png}
\figcap{Per-issue subtopic counts across the week from \texttt{state/metrics.csv}, seven issues, daily totals 10,
19, 28, 31, 28, 23 and 12. Wednesday 25 November's 31 is the week's maximum and Sunday 22 November's 10 its minimum.
22 November was built on the 23 November run, 23 November on
the 24 November run, and \textbf{24--28 November and this rollup on the 1 December 02Z run} (the 30 November 05Z
slot fired about 22 hours late).}

\footnotesize
\textbf{Expanding.} \textit{Burden, policy \& mitigation} 13 $\rightarrow$ \textbf{18} (policy evaluations ---
the Zero-Waste City double-ML panel, Hong Kong's two decades of traffic emissions --- and source attribution rather
than GBD re-analyses); \textit{Mechanistic toxicology} 11 $\rightarrow$ 14, led by the airway calcium-sensing
receptor (\textit{EBioMedicine}, tier A).

\vspace{1.2mm}
\textbf{Contracting.} \textit{Neuro / mental health} 7 $\rightarrow$ \textbf{3} (postpartum depression in the China
Southwest Birth Cohort, the Shenzhen sleep-disorder admissions series and a paediatric scoping review); \textit{Exposure}
38 $\rightarrow$ 33; \textit{Occupational \& indoor} 22 $\rightarrow$ 20, with its metadata-only share collapsing as
the overall abstract gap fell from 40 to 24 records.

\vspace{1.2mm}
\textbf{The inflection worth naming.} \textbf{Sensing turned from deployment to instrument physics} (17
$\rightarrow$ 21 records; tier A 2 $\rightarrow$ 4). The PurpleAir self-heating study (\textit{Sensors}) shows the
monitor's housing warms the PMS5003 detection zone more than a bare sensor, so a standard PurpleAir already reports
less PM$_{2.5}$ than a standalone PMS at high ambient RH, and an external heater reproduces regulatory low-RH sampling
(Santa Rosa field test plus CFD; no magnitudes in the abstract). Offline aerosol mass spectrometry on routine SPARTAN
Teflon filters (\textit{AMT}) reaches detection limits of 1.7\,$\mu$g OA and 0.43\,$\mu$g sulfate per filter;
nine-wavelength aethalometers at seven European sites support a two-dimensional absorption \AA{}ngstr\"om exponent;
a physics-embedded network (Deep-GF-PRM) maps HTDMA responses straight to growth-factor modes. The audit of the
Kaggle/OpenWeatherMap Luzon panel (Research Square) is the week's cautionary result: ten cities 72--356\,km from
their stated coordinates, 15 cities in five groups of identical daily means, median $r$ 0.15 against 13 reference
stations, the product reading about half the measured level, and CAMS more accurate at 10 of 13. \textbf{The shared
weakness}: every one of these characterises a bias without a correction an operator could apply --- the self-heating
paper gives no RH-response curve, the Delhi network (\textit{PNAS}) does not describe its calibration.

\vspace{1.2mm}
\textbf{Last week's test} (a microenvironment or health study reporting reference or gravimetric co-location for its
low-cost sensor in the aerosol actually measured, or a cohort estimate on a station-held-out exposure surface)
\textbf{was met only in part.} The PurpleAir self-heating field comparison tests the sensor in the humid ambient
aerosol it is used in, but reports no co-located FEM. The national Street View ML-LUR (\textit{ES\&T}) reports
random 10-fold CV (R$^2$ 0.75 for PM$_{2.5}$) and an external check against calibrated PurpleAir without statistics in
the abstract --- not station-held-out. No health estimate used a sensor exposure.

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
\textbf{Exposure basis (x1).} 5 of 151 records rest on a low-cost sensor or network (3\,\%), against 9 (6\,\%) last
week and 15 of 523 (3\,\%) in October --- the Delhi network, the PurpleAir self-heating study, the TwinAIR indoor
network, the Vietnamese hospitality-venue IQAir survey and a metadata-only solar-powered network; 5 rest on a
personal or wearable monitor (NYC runners, British Columbia wildland firefighters, the Justa cooks, foundry workers,
a metadata-only commuting study). On the health side, where a basis is recoverable (n=71), \textbf{46\,\% measured,
48\,\% modelled or satellite-fused, 6\,\% proxy}, against 59/36/5 last week and the October baseline of 36/42/22.
The swing is compositional: the week's large cohorts (PURE-China, two Taiwanese stable-address cohorts, UK Biobank
twice, SRTR transplant candidates, CHARLS, the Pearl River Delta oxidative-potential survey) all assign exposure from
kriged, gridded, satellite-ML or LUR surfaces, while the measured half is occupational, indoor and laboratory work.
\emph{None of the 46 effect estimates rests on a low-cost sensor exposure.} A modelling paper parameterised on ELAPSE
(\textit{Toxics}) makes the consequence explicit: classical monitoring error attenuates Cox HRs toward the null, more
so at low concentrations, with an irreducible floor set by the exposure model's validation accuracy.

\vspace{1.5mm}
\textbf{Increments and precision (x2).} Of the 38 ratio estimates, 11 are per IQR or SD, 9 per 10\,$\mu$g/m$^3$,
8 categorical contrasts, 1 per unit, and \textbf{9 are classed ``increment not recorded''} --- 24\,\%, against
10\,\% last week. Seven genuinely state none (Saudi Google-Trends series 2, the 25 November Taiwanese cohort 3, the
South Carolina three-generation cohort 2); the two US transplant-waitlist HRs are per 5\,$\mu$g/m$^3$, a class the
classifier still lacks. The Egger intercept is \textbf{2.60 (SE 1.12, n=38)}, against 3.57 (SE 1.18, n=20) last
week: small-study asymmetry persists but eased as the large cohorts added precise estimates near 1.05--1.15. The 38
come from 21 sources with nested sets (Pearl River Delta oxidative potential 3, Taiwan 25 November 3 and 26 November 3,
China Southwest Birth Cohort 3), so the intercept is descriptive. The funnel is \textbf{not} a pooled estimate:
increments, contrasts and endpoints differ, and many estimates share a sample.

\vspace{1.5mm}
\textbf{Within-family heterogeneity.} \textbf{No family qualifies this week, and no I$^2$ is reported.} The nearest
candidates fail on increment or independence: cancer appears as mortality in the 26 November Taiwanese cohort (PM$_{10}$
aHR 1.10, 1.05--1.15, per 10\,$\mu$g/m$^3$), as mortality in the 25 November Taiwanese cohort (PM$_{2.5}$ aHR 1.05,
1.03--1.08, increment not stated) and as incidence in CHARLS (PM$_{2.5}$ HR 1.133, 1.069--1.20, per 10\,$\mu$g/m$^3$) ---
different pollutants, increments and endpoints. The two Taiwanese cohorts (83,257 and 82,579 adults with stable
addresses, both with University of Taipei authors and kriged exposure) may well draw on one source population; until
the full texts settle it they are treated as overlapping, not independent.

\vspace{4mm}

% -------------------------------------------------------------- venues + trials
""" + BRK + SEC("Venues, groups, trial watch, and what the pipeline did") + r"""\footnotesize
\textbf{Venues.} \textit{Atmosphere} leads at \textbf{8}, then \textit{Atmos Chem Phys}, Research Square,
\textit{Environ Sci Technol} and \textit{Toxics} 7 each, \textit{Front Public Health} 6, \textit{Ecotoxicol Environ
Saf} and \textit{Environ Int} 5 each. Research Square again carried the most sensing-relevant preprint (the Luzon
panel audit).

\vspace{1.5mm}
\textbf{Recurring groups.} The \texttt{affil} field is empty, ``not stated'' or partial for 52 of 151 records
(34\,\%); 27 of them are from 22--23 November, issues built before affiliations were filled routinely. No institution
reaches three mentions. \textbf{Three pairs are coherent.} \textbf{University of Taipei}: the two Taiwanese
stable-address mortality cohorts above. \textbf{Icahn School of Medicine at Mount Sinai}: wearable PM$_{2.5}$ dose in
NYC runners and 11-year NYCCAS PM$_{2.5}$ and black carbon in 20,118 COVID-19 inpatients --- one city, one
exposure surface, two scales. \textbf{Fudan University}: UK Biobank incident cataract (HR 1.05, 1.03--1.06) and a
concentrated-ambient-PM$_{2.5}$ mouse model. University of California Irvine (brake-pad DCHA release; South Carolina
grandchild preterm birth) and University of Chicago (paediatric scoping review; SRTR waitlist) recur without a shared
theme. Scite counts were not retrieved; for records days old they would be uninformative.

\vspace{1.5mm}
""" + TRIALS + r"""

\vspace{1.5mm}
\textbf{What the harvesting legs did.} \textbf{Crossref-by-ISSN} supplied 27--59 records/day on 24--28 November and
1 on 29 November; \textbf{Europe PMC} 29--88/day, with 11--27 records/day already in an earlier day's set and removed
by the cross-day candidate set (\texttt{\_xday\_1130.py}); \textbf{PubMed E-utilities} health 6--25/day, sensing
4--8/day on 24--26 November and zero from Thanksgiving; the \textbf{PubMed connector} (EDAT 23--29 November, 103
PMIDs) appended 3--9/day and recovered 12 records entered on 23 November after that day's harvest. \textbf{OpenAlex}:
HTTP leg 403 all week, connector absent this session; \textbf{arXiv} no in-window record; \textbf{alphaXiv,
bioRxiv/medRxiv and Wiley} connectors absent. \textbf{Consensus}, \textbf{Amass} literature backfill and
\textbf{Scite} were not run. Two build defects surfaced: a combining diaeresis (U+0308) and subscript digits
(U+2082, U+2085) in harvested titles stopped pdflatex until the corpus was NFC-normalised and the subscripts
rewritten; \texttt{plots.py} aborts on design labels it does not know.

\vspace{2mm}
% -------------------------------------------------------------- gaps
""" + SEC("Open gaps") + r"""\footnotesize
\begin{itemize}
\item \textbf{Biases without corrections.} PurpleAir self-heating, the Delhi rural excess and the Luzon feed audit each
size a problem but give no transferable correction (RH-response curve, site-stratified calibration, a vetted
replacement feed). An operator cannot act on any of them yet.

\item \textbf{Composition over mass, still unmeasured by sensors.} The week's mechanistic signal ran on cation content
(CaSR, asthma exacerbation tracking PM calcium), oxidative potential (Pearl River Delta DTT, 788,472 adults), particle
radioactivity (Normative Aging Study gross $\beta$ and blood pressure) and brake-wear chemistry. None is observable by
an optical mass sensor.

\item \textbf{Trials stay null by assignment.} Justa (230 Honduran cooks, six rounds of 24-h personal PM$_{2.5}$): stove
assignment moved neither CRP ($-7.32$\,\%, $-18.54$ to 5.44) nor IL-8 (+4.50\,\%, $-2.27$ to 11.74), while measured
exposure was associated with IL-8, TNF-$\alpha$ and IL-1$\beta$ --- the exposure contrast the intervention delivered
was smaller than the one cooks already lived with. The new statin and HEPA registrations will meet the same problem
unless they measure delivered exposure.

\item \textbf{Increment classes.} 24\,\% of ratio estimates carry no recorded increment; per-5\,$\mu$g/m$^3$ still has
no class in x2.

\item \textbf{Pipeline defects carried forward}: Unicode in harvested titles (now normalised in the authoring
\texttt{\_src.py}); unknown design labels abort \texttt{plots.py}; several geographies (Honduras, Malta, Romania,
Slovenia) unmapped; OpenAlex unavailable on both legs; \texttt{.git} lock debris on the delete-restricted mount.
\end{itemize}

\vspace{1.5mm}
\textbf{Research direction.} Two weeks ago the sensing literature mapped its failure envelope; last week it carried the
ambient calibration problem indoors; this week it traced the problem into the instrument --- housing heat, sample
drying, feed provenance. The health literature meanwhile scaled up on modelled surfaces (eleven cohorts of more than
40,000 people) whose small slopes are exactly what classical exposure error attenuates. \textbf{Test for W49}: a published
RH- or composition-dependent correction for a low-cost optical sensor with a co-located reference, or any health
estimate whose exposure comes from a corrected sensor network.

\clearpage

"""
s = s[:i] + body + s[j:]
i = s.index(r"Period \textbf{15 -- 21 November 2026}"); j = s.index(r"\end{keybox}", i)
s = s[:i] + r"""Period \textbf{22 -- 28 November 2026}, Sunday to Saturday, \textbf{seven daily issues},
\textbf{151 records}, \textbf{151 unique DOIs}, no record without a DOI. This rollup is
\textbf{aggregation only}: it re-reads \texttt{state/corpus/*.json}, \texttt{state/metrics.csv} and
\texttt{state/trials.json} over the period and \textbf{queries no literature API}; every record was gated by
\texttt{check\_dois.py} at daily-issue time. Tier mix \textbf{15 A, 73 B, 63 C}. The 22 November daily was built on
the 23 November run, 23 November on the 24 November run, and 24--28 November (with 29 November) and this rollup on
the \textbf{1 December 02Z run}. Effect estimates are transcribed verbatim from the daily issues on heterogeneous
contrasts and are \textbf{not} meta-analysed; no within-family I$^2$ qualified this week. Abstracts remain the
copyright of their respective publishers.\par}
""" + s[j:]
open("build/weekly.tex", "w").write(s); print("ok", len(s))
