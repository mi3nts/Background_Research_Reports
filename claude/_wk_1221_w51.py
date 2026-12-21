# -*- coding: utf-8 -*-
"""Author build/w51/weekly.tex for W51 (13-19 Dec 2026) from the W49 source (2026-12-21 run).
Numbers from _wkstats_1221_w51.py; captions in _wk_1221_w51_caps.py (checked against rendered figures).
Copied to build/weekly.tex only under build/lock_rollup (W50 is built concurrently)."""
import json
s = open("issues/weekly_2026-12-05.tex").read()
def rep(old, new):
    global s
    assert old in s, old[:70]; s = s.replace(old, new)
rep(r"\newcommand{\DIGESTDATE}{5 December 2026}", r"\newcommand{\DIGESTDATE}{19 December 2026}")
rep(r"\newcommand{\PERIODSTART}{29 November 2026}", r"\newcommand{\PERIODSTART}{13 December 2026}")
rep(r"\newcommand{\PERIODEND}{5 December 2026}", r"\newcommand{\PERIODEND}{19 December 2026}")
rep(r"\mbox{220 records pooled from 7 daily issues}", r"\mbox{194 records pooled from 7 daily issues}")
i = s.index(r"\begin{minipage}[t]{0.190\linewidth}\metric{220}"); j = s.index(r"\vspace{6mm}", i)
s = s[:i] + r"""\begin{minipage}[t]{0.190\linewidth}\metric{194}{RECORDS POOLED\\(194 UNIQUE DOIs)}{Deep}\end{minipage}\hfill
\begin{minipage}[t]{0.190\linewidth}\metric{41\%}{MEASUREMENT SIDE\\(80 RECORDS)}{Teal}\end{minipage}\hfill
\begin{minipage}[t]{0.190\linewidth}\metric{13}{LOW-COST SENSOR\\RECORDS (7\%)}{Sky}\end{minipage}\hfill
\begin{minipage}[t]{0.190\linewidth}\metric{51}{POOLED EFFECT\\ESTIMATES (51 WITH A CI)}{Amber}\end{minipage}\hfill
\begin{minipage}[t]{0.190\linewidth}\metric{21}{ABSTRACT-FREE\\(11\% OF WEEK)}{Clay}\end{minipage}

""" + s[j:]

T = json.load(open("state/trials.json"))
ntr = len([k for k, v in T.items() if isinstance(v, dict) and "title" in v]); nwin = len(T.get("windows", []))
TRIALS = (r"""\textbf{Trial watch.} One window covers the week, \textbf{12--20 December} (queried on the 21 December run):
ClinicalTrials.gov \texttt{LastUpdatePostDate} returned \textbf{2} hits, both already held --- \textbf{NCT07966608} EXPAIR
(IRD, Cotonou; cluster-randomised personalised air-pollution alerts, therapeutic education and filtering masks for 517
asthmatic adolescents in the A4A cohort; start 11 December 2026, not yet recruiting) and \textbf{NCT07540000}
INTERLUNG (Johns Hopkins, Bhaktapur; community respiratory-health intervention, n=800, recruiting). Amass TrialCore
(25 by Amass write date) surfaced only completed or lapsed chamber and education studies (NCT02017431 particle-depleted
diesel, NCT01792232, NCT04020237). \textbf{No new registration.} EXPAIR is the trial most tied to this week's
evidence: it is nested in the same Cotonou asthma programme whose sensor-backpack panel reported a personal PM$_1$
association on 15 December, and its alerts run on forecast exposure during the Harmattan. \texttt{trials.json}
holds \textbf{%d trials} over %d query windows; \texttt{analyze\_endpoints} was not run.""" % (ntr, nwin))

i = s.index("% -------------------------------------------------------------- week in one box")
j = s.index("% -------------------------------------------------------------- digest")
SEC = lambda t, r=r"\vspace{2.5mm}": "\\section*{\\sffamily\\bfseries\\color{Deep}%s}\n\\vspace{-1.5mm}{\\color{Teal}\\rule{\\linewidth}{1.1pt}}%s\n\n" % (t, r)
BRK = "\\par\\vskip 0pt plus 14\\baselineskip\\penalty-200\\vskip 0pt plus -14\\baselineskip\n"
CAP = {}
exec(open("_wk_1221_w51_caps.py", encoding="utf-8").read(), {"CAP": CAP})
body = "% -------------------------------------------------------------- week in one box\n" + SEC("The week in one paragraph") + r"""\begin{keybox}
{\sffamily\bfseries\small\color{Deep}The week audited its exposure surfaces. Exposure assessment \& modelling jumped
from 31 to 50 records, and the best of them measure how wrong the products are rather than adding another map:
Saudi Arabia's national MERRA-2/CNN PM$_{2.5}$ reads 38--48\,\% high in Dhahran and Jeddah and correlates at
$r$ 0.13 with Riyadh's daily values; a European black-carbon inversion puts emissions 13\,\% above the inventory and
finds the answer hinges on the assumed mass absorption cross-section; and in NAKO the same PM$_{2.5}$ surface gives a
BMI slope of 0.10 (0.07--0.13) with a 50\,m buffer and 0.02 ($-$0.02 to 0.07) with 2\,km. On the health side,
Cotonou produced a personal-sensor slope with an interval --- PM$_1$ OR 1.15 (1.00--1.32) per 1\,$\mu$g/m$^3$ ---
from an uncalibrated-as-reported backpack.}\\[1.4mm]
\footnotesize
\textbf{Scale.} \textbf{194 records} over seven issues on daily totals 13, 26, 35, 35, 40, 33 and 12, against 158 in
W50 (6--12 December) and 220 in W49. \textbf{All ten subtopics populated} for the thirteenth week running. Every
daily in the week was built on the \textbf{21 December run}: no scheduled run completed between 12 and 20 December.

\textbf{The measurement side rose to 41\,\%} (80 records): \textit{Exposure assessment \& modelling} 31
$\rightarrow$ \textbf{50}, \textit{Sensing} 27 $\rightarrow$ 30. Share series 36 (W48), 36 (W49), 37 (W50),
\textbf{41\,\%}.

\textbf{Health side.} \textit{Burden, policy \& mitigation} 19 $\rightarrow$ 25, \textit{Occupational \& indoor}
20 $\rightarrow$ 25, \textit{Neuro / mental health} 6 $\rightarrow$ \textbf{11}, \textit{Respiratory} 15
$\rightarrow$ 16, \textit{Mechanistic} 10 $\rightarrow$ 11, \textit{Cardiovascular} 12 $\rightarrow$ 12;
\textit{Other clinical} 10 $\rightarrow$ 9 and \textit{Reproductive} 8 $\rightarrow$ \textbf{5}.

\textbf{Estimates: 51, every one with an interval} (thirteenth complete week), one per 3.8 records against one per
3.4 in W50. 42 on ratio scales (OR 27, HR 8, RR 5, IRR 2) and 9 on difference scales (GPA points 2, $\beta$ 2,
\% change 2, WQS $\beta$ 1, litres 1, milliseconds 1).

\textbf{Abstract gap 21 of 194 (11\,\%)}, from 18\,\% in W50. \textbf{Tier mix 23 A, 91 B, 80 C} --- tier A at
\textbf{12\,\%} (13\,\% in W50).
\end{keybox}

\clearpage

% -------------------------------------------------------------- trend
""" + SEC("Subtopic trend and inflection") + r"""\noindent\includegraphics[width=\linewidth]{\FIGDIR/w1_subtopic_trend.png}
\figcap{Per-issue subtopic counts across the week from \texttt{state/metrics.csv}, seven issues, daily totals 13, 26,
35, 35, 40, 33 and 12. Thursday 17 December's 40 is the maximum; the two weekend issues (13 and 19 December) are the
minima, as every week. All seven were backfilled on the 21 December run against the same per-day windows a
scheduled run would have used.}

\footnotesize
\textbf{Expanding.} \textit{Exposure assessment \& modelling} 31 $\rightarrow$ \textbf{50}: besides the product
audits, CAMS EAC4 AOD against 178 AERONET stations over 2003--2024 (more than 1.6 million collocations; $R$ 0.84,
RMSE 0.13, trend sign right at 98.8\,\% of significant sites), Hong Kong road-level commuting-period PM$_{2.5}$ with
top-of-atmosphere reflectance (leave-one-station-out $R^2$ 0.83 morning, 0.80 evening), the Tuoji Island 2012--2023
PMF record (combustion factor 43.4 $\rightarrow$ 13.7\,\%; nitrate/sulfate 0.64 $\rightarrow$ 2.08), and Guangzhou's
activity-based inhaled dose, which departs from concentration-based dose by about 115\,$\mu$g/day.
\textit{Neuro / mental health} 6 $\rightarrow$ 11: DANLIFE (862,906 Danish children; 15-year PM$_{2.5}$ lowers
ninth-grade GPA by 0.81, 0.74--0.87, points per 5\,$\mu$g/m$^3$ in the low-adversity group), a 442,221-adult
schizophrenia-spectrum cohort (composite score HR 1.24, 1.17--1.32), and two evidence syntheses on ADHD/ASD and ASD
whose conclusions are weaker than their headlines (114 of 122 GRADE bodies very low certainty; harmonised PM$_{2.5}$
OR 1.16, 0.94--1.43, I$^2$ 91\,\% as reported).

\vspace{1.2mm}
\textbf{Contracting.} \textit{Reproductive \& developmental} 8 $\rightarrow$ 5, though it holds the week's most
informative composition result: Foshan, 148,077 mother--infant pairs, preterm birth per IQR OR 1.169 (1.110--1.231)
for nitrate and 1.157 (1.103--1.212) for ammonium, against 1.061 (1.020--1.104) for PM$_{2.5}$ mass and a null black
carbon (1.030, 0.997--1.065).

\vspace{1.2mm}
\textbf{The inflection worth naming.} \textbf{Exposure products are now being scored against independent truth, and
they lose} (Exposure 31 $\rightarrow$ 50, with four tier-A exposure records: Hong Kong road-level PM$_{2.5}$,
the BC inversion, CAMS AOD and the NAKO linkage study). The Saudi evaluation finds a widely used satellite--reanalysis
product biased 38--48\,\% high at coastal monitors and uncorrelated in the capital; the BC inversion shows a top-down
estimate (394 $\pm$ 16\,Gg) that sits 13\,\% above the bottom-up inventory and moves most with the mass absorption
cross-section --- the same constant that converts every aethalometer and optical BC sensor from attenuation to mass;
nanochar (\textit{Sci.\ Adv.}) describes carbonised organic particles that most BC instruments under-detect; and the
NAKO paper shows that a fivefold attenuation of a cohort slope can come from the linkage radius alone. Meanwhile the
Korean PM-warning study (\textit{JAMA Health Forum}) exploits forecast error to match warning and non-warning days at
near-identical observed PM$_{2.5}$ and finds emergency care use RR 0.98 (0.97--0.99), so the information layer itself
has a measurable health effect. \textbf{The shared weakness}: none of the audits propagates its error into a health
estimate, and the cohorts of the week (NAKO periodontitis and BMI, UK Biobank thyroid, CKD, OPTN heart transplant,
Norway fractures) still run on modelled surfaces whose site-held-out error is not reported in the abstracts.

\vspace{1.2mm}
\textbf{The standing test} (set in W49: a health estimate with a confidence interval whose exposure comes from a
corrected low-cost network validated site-held-out, or a field RH correction published with co-located reference
data; the W50 rollup is built in this same run and scores its own week) \textbf{was met in part.} Cotonou is the
first health slope with an interval on a low-cost personal sensor in the watch's recent weeks, but the abstract
describes neither the sensor nor its calibration, and a PM$_1$ effect beside null PM$_{2.5}$ from the same optical
channel is hard to reconcile. AirUMamba (Los Angeles) evaluates a calibrated sensor network at held-out sensors, but
carries no health outcome; the simulated six-node edge--fog pipeline cuts RMSE from 6.21 to 4.86\,$\mu$g/m$^3$ with
peer-consensus drift correction but is not field data. No field RH correction appeared.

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
\textbf{Exposure basis (x1).} 13 of 194 records rest on a low-cost sensor or network (7\,\%), against 8 (5\,\%) in W50
and 18 (8\,\%) in W49; two rest on a personal or wearable monitor (the Wuhan HIV vitamin-D trial's personal PM, and
the Einstein Aging Study's Atmotube Pro). Ten of the 13 sensor records are on the measurement side (8 sensing, 2 exposure) and most are
descriptive (Tashkent, Almaty, Chernivtsi, Banjarbaru, a single residence); the health-side ones are the Cotonou panel,
Bradford's PurpleAir schools and the Dhaka garment-factory IoT series. On the health side, where a basis is
recoverable (n=89), \textbf{45\,\% measured, 44\,\% modelled or satellite-fused, 11\,\% proxy}, against 56/34/10 in
W50 and the October baseline of 36/42/22. The measured share fell because this week's large cohorts (NAKO, UK Biobank,
DANLIFE, the CKD and OPTN registries, Norway, Brazil) all use modelled surfaces; most measured health-side records are
laboratory or occupational exposures. \emph{One of the 51 estimates rests on a low-cost sensor exposure} (Cotonou,
plus its uninformative dust contrast).

\vspace{1.5mm}
\textbf{Increments and precision (x2).} Of the 42 ratio estimates, 16 are per IQR or SD, 13 categorical contrasts, 6
per 1\,$\mu$g/m$^3$ or unit, 1 per 10\,$\mu$g/m$^3$, and \textbf{6 are classed ``increment not recorded''} --- 14\,\%,
against 18\,\% in W50. Of these, the ASD meta-analysis is per 5\,$\mu$g/m$^3$ (no class), the two haematological MR
estimates are per genetically proxied unit, and the Korean allergic-conjunctivitis and Seoul eGFR estimates state
none. The per-10\,$\mu$g/m$^3$ class nearly vanished (1 of 42, against 14 of 40 in W50): the week's cohorts report per
IQR, per 1\,$\mu$g/m$^3$ or per 5\,$\mu$g/m$^3$. 35 of 42 exclude the null. The Egger intercept is \textbf{2.88 (SE
0.51, n=42)}, against 3.75 (SE 1.33, n=40) in W50: persistent small-study asymmetry, driven here by the wide
occupational and wildfire-survey contrasts (iron-ore phlegm OR 50.6; Harmattan dust OR 30.5). The 42 come from 24
sources with nested sets up to 5 (Foshan components), so the intercept is descriptive. The funnel is \textbf{not} a
pooled estimate: increments, contrasts and endpoints differ, and many estimates share a sample.

\vspace{1.5mm}
\textbf{Within-family heterogeneity.} \textbf{No family qualifies, and no I$^2$ is computed.} The repeated endpoints
are within-study (Foshan components, NAKO bleeding gums vs loose teeth, Shandong asphyxia mass vs mixture, the two
Norway fracture strata) or differ in metric and increment across studies (preterm birth per IQR in Foshan only;
autism per 5\,$\mu$g/m$^3$ pooled vs per IQR elsewhere). The only I$^2$ in the week is the ASD meta-analysis's own
91\,\%, quoted as reported.

\vspace{4mm}

% -------------------------------------------------------------- venues + trials
""" + BRK + SEC("Venues, groups, trial watch, and what the pipeline did") + r"""\footnotesize
\textbf{Venues.} \textbf{Research Square} leads at \textbf{12}, then \textit{Atmosphere} 9, \textit{Atmos Chem Phys}
8, \textit{BMC Public Health} 6, \textit{Environ Sci Technol} and \textit{Atmospheric Environment} 5 each,
\textit{Environment International} and \textit{Environ Pollut} 4 each. The OpenAlex publication-date leg is again what
puts Research Square at the top; ACP carried four of the week's exposure-product and source records (BC inversion,
CAMS AOD, Tuoji PMF, bark-beetle SOA).

\vspace{1.5mm}
\textbf{Recurring groups.} \textbf{The \texttt{affil} field is filled for only 3 of 194 records} (the parallel
authoring of this backfill fetched OpenAlex affiliations for tier-A records only, and few of those were written), so
no institutional cluster can be read from stored data this week; that is a process defect, logged below. What recurs
at the level of cohorts and places: \textbf{NAKO} twice (periodontitis, OR 1.05 per IQR for bleeding gums; the
buffer-size linkage study), \textbf{UK Biobank} twice (thyroid nodules; the metabolomic reproductive-disease
signature), \textbf{Natal, Brazil} twice (AERMOD avenue increments; a re-analysis of mobile campaigns), \textbf{Opole,
Poland} twice (cement-plant moss bags; stork feathers, lichens and webs) and the \textbf{KPEx/ASIA-AQ} campaign over
southwestern Taiwan twice (both metadata only). Scite counts were not retrieved; for records days old they would be
uninformative.

\vspace{1.5mm}
""" + TRIALS + r"""

\vspace{1.5mm}
\textbf{What the harvesting legs did.} \textbf{PubMed E-utilities} health 1--15/day (1 on Saturday 19 December);
\textbf{Europe PMC} 11--55/day; \textbf{Crossref-by-ISSN} 11--61/day after re-running days that hit HTTP 429 in
parallel; the \textbf{PubMed connector} (EDAT 12--20 December, 98 PMIDs) appended 1--9/day; the \textbf{OpenAlex
publication-date leg} (public API) appended 9--21/day after the off-topic title screen, with OpenAlex PMIDs now
dropped on merge. Cross-day candidate sets removed 4--20 earlier-day duplicates per day. \textbf{arXiv} had nothing in
window; the OpenAlex created-date harvester still returns 403. \textbf{bioRxiv/medRxiv, alphaXiv, Wiley Scholar
Gateway, Consensus, Scite} and the scholar\_mcp / paper-search cross-checks were not run. Build defects: non-ASCII
characters in harvested titles stopped pdflatex on several days ($\beta$, $\kappa$, zero-width space, Cyrillic) and were
mapped per day in \texttt{\_src.py} rather than centrally; Uzbekistan and Benin are missing from \texttt{plots.py}'s
geography map; two DOIs were withdrawn at the gate on 17 December (an OpenAlex DOI returning 404, a conference abstract
with no DOI).

\vspace{2mm}
% -------------------------------------------------------------- gaps
""" + SEC("Open gaps") + r"""\footnotesize
\begin{itemize}
\item \textbf{Audits stop short of health.} The Saudi product bias, the BC mass-absorption sensitivity and the NAKO
buffer effect are each large enough to move a cohort slope, and none is carried into one. A health estimate re-run on
an audited or corrected surface is the missing object.

\item \textbf{Sensor health slopes without sensor metadata.} Cotonou reports an interval but not the sensor make,
calibration or humidity handling --- under Harmattan dust those decide whether the PM$_1$ finding survives.

\item \textbf{Composition beyond mass.} Nitrate and ammonium carry Foshan's preterm-birth signal, sulfate the CHNS
CKM association, nanochar escapes BC instruments: optical mass sensors see none of it.

\item \textbf{Increment classes.} Per-5\,$\mu$g/m$^3$ estimates (DANLIFE, the ASD meta-analysis) and per-unit genetic
proxies still have no class in x2.

\item \textbf{Affiliations.} 3 of 194 records carry \texttt{affil}; the author-cluster section needs OpenAlex
\texttt{get\_work} run on every admitted DOI, as the prompt requires.
\end{itemize}

\vspace{1.5mm}
\textbf{Research direction.} The sensing literature spent November mapping its own failure modes; in December the
exposure-modelling literature began doing the same to reanalysis, satellite and inventory products, and the two lines
now share a variable --- optical mass conversion (mass absorption cross-section for BC, humidity growth for PM) ---
that dense low-cost networks could constrain if they were co-located with filters. The health side continues to scale
on modelled surfaces with small, tight slopes. \textbf{Test for W52}: a health estimate with a confidence interval
re-computed on a corrected or audited exposure surface (sensor, satellite or inventory) and compared with the
uncorrected one, or a low-cost-sensor health study that reports sensor make, co-location and humidity correction
alongside its slope.

\clearpage

"""
s = s[:i] + body + s[j:]
i = s.index(r"Period \textbf{29 November -- 5 December 2026}"); j = s.index(r"\end{keybox}", i)
s = s[:i] + r"""Period \textbf{13 -- 19 December 2026}, Sunday to Saturday, \textbf{seven daily issues},
\textbf{194 records}, \textbf{194 unique DOIs}, no record without a DOI. This rollup is
\textbf{aggregation only}: it re-reads \texttt{state/corpus/*.json}, \texttt{state/metrics.csv} and
\texttt{state/trials.json} over the period and \textbf{queries no literature API}; every record was gated by
\texttt{check\_dois.py} at daily-issue time. Tier mix \textbf{23 A, 91 B, 80 C}. All seven dailies and this rollup
were built on the \textbf{21 December run}, which backfilled 12--20 December after the scheduled runs of those days did
not fire. Effect estimates are transcribed verbatim from the daily issues on heterogeneous contrasts and are
\textbf{not} meta-analysed; no within-family I$^2$ qualified this week. Abstracts remain the copyright of their
respective publishers.\par}
""" + s[j:]
open("build/w51/weekly.tex", "w").write(s); print("ok", len(s))
