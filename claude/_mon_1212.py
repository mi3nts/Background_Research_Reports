# -*- coding: utf-8 -*-
"""Author build/monthly.tex for November 2026 from the October source (2026-12-12 run).
Numbers from _mstats_1211.py and plots.py output over 2026-11-01..30; no API re-queried."""
s = open("issues/monthly_2026-10-31.tex").read()
def rep(old, new):
    global s
    assert old in s, old[:80]; s = s.replace(old, new)
def cut(a, b, new):
    global s
    i = s.index(a); j = s.index(b, i); s = s[:i] + new + s[j:]
rep(r"\newcommand{\DIGESTDATE}{31 October 2026}", r"\newcommand{\DIGESTDATE}{30 November 2026}")
rep(r"October 2026\;\;\textcolor{Coral}{\textbar}\;\;Entry window 1--31 October 2026, 31 daily issues",
    r"November 2026\;\;\textcolor{Coral}{\textbar}\;\;Entry window 1--30 November 2026, 30 daily issues")
rep(r"523 records pooled\par}", r"650 records pooled\par}")
cut(r"\begin{minipage}[t]{0.190\linewidth}\metric{523}", r"\vspace{6mm}", r"""\begin{minipage}[t]{0.190\linewidth}\metric{650}{RECORDS POOLED\\(30 DAILY ISSUES)}{Deep}\end{minipage}\hfill
\begin{minipage}[t]{0.190\linewidth}\metric{40}{LOW-COST SENSOR\\RECORDS (OCT 15)}{Teal}\end{minipage}\hfill
\begin{minipage}[t]{0.190\linewidth}\metric{169}{EFFECT ESTIMATES\\(169 WITH A CI)}{Sky}\end{minipage}\hfill
\begin{minipage}[t]{0.190\linewidth}\metric{70}{TIER-A\\RECORDS (11\%)}{Amber}\end{minipage}\hfill
\begin{minipage}[t]{0.190\linewidth}\metric{119}{METADATA-ONLY\\RECORDS (18\%)}{Clay}\end{minipage}

""")

SIGNAL = r"""\section*{\sffamily\bfseries\color{Deep}Signal of the month}
\vspace{-1.5mm}{\color{Coral}\rule{\linewidth}{1.1pt}}\vspace{2.5mm}

\begin{keybox}
{\sffamily\bfseries\small\color{Deep}November is the month the low-cost sensor stopped being the object
of study and became an audited input: 40 records rest on a low-cost sensor or network (15 in October),
used first as a data stream, then stress-tested at its failure modes, then taken apart as an instrument.
The health side did not follow: of 277 health records with a recoverable exposure, 53\,\% rest on
measured PM, almost all of it regulatory or personal samplers --- and no observed association in the
month rests on a calibrated low-cost network.}\\[1.4mm]
\footnotesize
\textbf{Input (W45).} A preprint assimilated 33 rural nodes into WRF-Chem for Delhi's stubble season and cut
Haryana mean fractional bias from $-$116.7\,\% to $-$56.8\,\%; a \textit{Nature Communications} paper carried a
dense Bihar network through ML gap-filling to district attributable mortality (3.2-fold spread) --- with
borrowed risk functions, not an observed association. A metrology-chain network calibration (Helsinki,
Antwerp) worked for temperature and humidity and was feasible for PM only on restricted subsets.
\textbf{Failure modes (W46).} Sensirion SPS30/SEN55 stayed usable through biomass smoke above
1000\,$\mu$g\,m$^{-3}$ in Arba Minch (accuracy error $\le$22\,\%, expanded uncertainty $\le$15\,\% against
gravimetry, \textit{AMT}); 19 months in Prague gave PM$_{2.5}$ R$^2$ 0.87 but PM$_{10}$ 0.50, dust invisible after
correction; a calibration transferred between units lost to the \emph{uncalibrated} sensor for PM$_{10}$.
\textbf{Microenvironments (W47).} Paired calibrated sensors in five New York schools: wildfire-day indoor
PM$_{2.5}$ 10.09 vs 3.71\,$\mu$g\,m$^{-3}$, infiltration 0.69--0.95. \textbf{Instrument physics (W48).} The
PurpleAir housing heats the PMS5003 detection zone and dries the sample; a free Luzon city feed proved to be
20 distinct series behind 40 names (median $r$ 0.15 against 13 reference stations); a 49-site calibrated
Delhi network found rural air about 20\,\% dirtier than urban air in every month.

\vspace{1mm}
\textbf{The month's verdict: the sensing literature is now doing the validation work the epidemiology will
need, but nobody has yet put a validated network on the exposure side of an observed health
association.}
\end{keybox}

\vspace{3mm}

"""
CHANGED = r"""\section*{\sffamily\bfseries\color{Deep}What changed in November}
\vspace{-1.5mm}{\color{Coral}\rule{\linewidth}{1.1pt}}\vspace{2.5mm}

\footnotesize
\begin{itemize}
\item \textbf{Volume rose 24\,\% and held flat by week.} 650 records against 523 in October, on
Sunday--Saturday totals of 151 (1--7 Nov), 157, 145, 151 and 46 (29--30 Nov, partial). Daily volume ran
from \textbf{2} (29 Nov) to \textbf{44} (30 Nov). All 650 carry a unique DOI. The measurement share (sensing
plus exposure) read 40, 39, 38, 36 and 35\,\% by week, 38\,\% for the month (October 40\,\%).
\textit{Exposure assessment \& modelling} stayed the largest band at 159 (24\,\%), \textit{Sensing} 89 (14\,\%).

\item \textbf{The health side grew where October had thinned.} \textit{Occupational \& indoor} 50
$\rightarrow$ \textbf{82} (13\,\%), led by the W47 microenvironment week (22 records: subway platforms,
classrooms in smoke, ski-wax benches, milling markets); \textit{Cardiovascular \& metabolic} 28 $\rightarrow$
\textbf{47}; \textit{Other clinical} 28 $\rightarrow$ 38; \textit{Respiratory} 40 $\rightarrow$ 49.
\textit{Mechanistic toxicology} was flat (58) and \textit{Neuro / mental health} fell back to 3 records in W48.

\item \textbf{Estimates became denser and better reported.} 169 estimates (113 in October), \textbf{every one
with an interval} for the fifth consecutive month; 141 on ratio scales (HR 41, OR 37, RR 29, aOR 12, PR 9,
aHR 6, others 7). Of the 141, \textbf{117 exclude the null in the harmful direction, 5 fall below it and 19
cross it}. Increment reporting remains the weak point: per IQR/SD 43, categorical 31, per 10\,$\mu$g\,m$^{-3}$ 29,
per 1\,$\mu$g\,m$^{-3}$ 9 and \textbf{29 (21\,\%) with no increment recorded}. Funnel asymmetry (Egger intercept
3.85, SE 0.42, $n$=141) is consistent with small-study and reporting effects; the funnel is a catalogue,
not a pooled estimate.

\item \textbf{The measured-exposure records were personal or household, not network.} Rural Beijing
solid-fuel panel (1,064 adults, outdoor, household and personal PM$_{2.5}$ plus personal black carbon):
TNF-$\alpha$ +1.9\,\% (0.2--3.6) per 10\,$\mu$g\,m$^{-3}$ outdoor PM$_{2.5}$, null for personal exposure (11 Nov).
Justa stepped-wedge cookstove trial (230 Honduran cooks, six rounds of 24-h personal and kitchen PM$_{2.5}$
and BC): ITT CRP $-$7.32\,\% ($-$18.54 to 5.44) --- null by assignment, positive exposure--response for IL-8,
TNF-$\alpha$ and IL-1$\beta$ (27 Nov). Philadelphia subway platforms: PM$_{2.5}$ 5.1$\times$, BC 16.5$\times$ and UFP
lung-deposited surface area 1.9$\times$ street level (18 Nov).

\item \textbf{Smoke stayed modelled.} Wildfire PM$_{2.5}$ and mortality pooled at RR 1.066 per
10\,$\mu$g\,m$^{-3}$ (W46); a plume-plus-heat contrast in dialysis patients reached RR 1.92; 70 records named
wildfire or smoke. The month's strongest long-follow-up cohort, Whitehall II (7,240 participants, three
hs-cTnI measures over 16 years), gave +5.6\,\% troponin I (0.2--11.4) per 5\,$\mu$g\,m$^{-3}$ of modelled PM$_{2.5}$
with 9--16\,\% mediated by lipids and IL-6 (30 Nov).

\item \textbf{Preprints and indexing.} Preprints rose to 58 (Research Square 44, medRxiv 6, Preprints.org 4,
bioRxiv 2), against 33 in October; tier A fell to 70 (11\,\%, from 14\,\%); metadata-only fell to 119
(18\,\%, from 21\,\%).
\end{itemize}

\clearpage

"""
s_i = s.index(r"\section*{\sffamily\bfseries\color{Deep}Signal of the month}")
s_j = s.index(r"% ==================================================================== FIGURES")
s = s[:s_i] + SIGNAL + CHANGED + s[s_j:]

FIGS = r"""\section*{\sffamily\bfseries\color{Deep}Corpus analytics --- November 2026}
\vspace{-1.5mm}{\color{Coral}\rule{\linewidth}{1.1pt}}\vspace{2.5mm}

\noindent\includegraphics[width=\linewidth]{\FIGDIR/f1_subtopics.png}
\figcap{Subtopic distribution across all 650 pooled records; all ten subtopics populated.
\textit{Exposure assessment \& modelling} 159 (24\,\%) and \textit{Sensing, forecasting \& instrumentation}
89 (14\,\%) together hold 38\,\% (October 40\,\%). \textit{Occupational \& indoor} 82, \textit{Burden, policy \&
mitigation} 71, \textit{Mechanistic toxicology} 58, \textit{Respiratory \& allergic} 49, \textit{Cardiovascular \&
metabolic} 47, \textit{Other clinical} 38, \textit{Reproductive \& developmental} 30, \textit{Neuro / mental health}
27. Single-label assignment by dominant contribution.}

\vspace{3mm}

\noindent\includegraphics[width=\linewidth]{\FIGDIR/w1_subtopic_trend.png}
\figcap{Records per Sunday--Saturday week by subtopic across the 30 November issues (the last week is
partial): 151, 157, 145, 151 and 46. \textit{Exposure} ran 40, 40, 38, 33, 8; \textit{Occupational \& indoor}
peaked at 22 in 15--21 Nov; \textit{Sensing} 21, 22, 17, 21, 8. Issues for 24--29 Nov and 30 Nov were built late on
recovery runs (1 and 4 December); each kept its own entry-date window.}

\vspace{3mm}
\noindent\includegraphics[width=\linewidth]{\FIGDIR/f2a_architecture.png}
\figcap{Study architecture. Metadata-only 119, measurement campaigns 117, modelling/inventory 90, reviews 65,
cohorts 59, experimental/toxicology 53, cross-sectional 50, acute designs 30, ecological 27 (now one bar ---
October's label-map split is fixed), chamber/laboratory 26, trials or interventions 10, sensor co-location 2,
tools/software 2. \textbf{Metadata-only fell for the first time}, 21\,\% $\rightarrow$ 18\,\%.}

\clearpage

%% f2b_endpoint.png DELIBERATELY OMITTED (as Aug-Oct): ENDPOINT_CANON is still unbounded at month scale.
\begin{keybox}
{\sffamily\bfseries\footnotesize\color{Deep}Health endpoint distribution --- not drawn}\\[1.2mm]
\footnotesize
The endpoint figure is omitted for the fourth month running: the canonical endpoint map is still uncapped,
so at month scale the chart is several dozen rows at an unreadable size. \textbf{Fix still owed}: cap the map
at $\sim$20 categories.
\end{keybox}

\vspace{3mm}

\noindent\includegraphics[width=\linewidth]{\FIGDIR/f3_metric_geography.png}
\figcap{Left --- particle metric. PM$_{2.5}$ alone 241, unspeciated PM or emissions 204, PM$_{2.5}$ with PM$_{10}$ 120,
optical properties 24, size-resolved number 17, PM$_{10}$ alone 16, composition/speciation 10, ultrafine 8,
bioaerosol/coarse 4, composite indices 3, respirable dust 3. Number metrics (size-resolved plus ultrafine) 25
records (3.8\,\%, October 4.4\,\%). Right --- geography. Global / multi-region 162 (inflated by metadata-only
records and six geo strings the map does not yet cover), \textbf{China 148 (23\,\%)}, North America 96, Europe 79,
South Asia 45, East Asia ex-China 39, \textbf{Sub-Saharan Africa 25} (14 in October), Southeast Asia 23, Middle
East \& N.\ Africa 13, Latin America 11, Oceania 5, polar/remote marine 3, Central Asia 1.}

\clearpage

\noindent\includegraphics[width=\linewidth]{\FIGDIR/f4_heatmap.png}
\figcap{Subtopic $\times$ study-architecture cross-tabulation. Dense cells: exposure $\times$ modelling, sensing
$\times$ measurement campaign, occupational $\times$ measurement campaign (the microenvironment work), and
metadata-only across every row. The trial column is nearly empty in every health subtopic.}

\vspace{3mm}

\noindent\includegraphics[width=\linewidth]{\FIGDIR/f6_lifecourse.png}
\figcap{Life-course windows across the month (non-exclusive; only records with an identifiable human window).
In utero 35, infancy/childhood 36, adolescence 20, working age \\textbf{106}, older adults 50 (October 30, 36, 11, 54, 29). Working age doubled with the occupational and microenvironment records; \\textbf{adolescence is still the thinnest window}, though it nearly doubled.}

\clearpage

FOREST_BLOCK

\clearpage

"""
f_i = s.index(r"\section*{\sffamily\bfseries\color{Deep}Corpus analytics --- October 2026}")
f_j = s.index(r"\section*{\sffamily\bfseries\color{Deep}Emerging, fading, and recurring}")
FOREST = r"""\noindent\includegraphics[width=\linewidth,height=0.80\textheight,keepaspectratio]{\FIGDIR/f5_forest.png}
\figcap{Quantitative effect estimates extracted across November, panel 1 of 6. \textbf{This is not a
meta-analysis and no pooled summary is drawn.} Contrasts are not commensurable (per 1, per 5, per 10, per IQR,
categorical and smoke-fraction contrasts) and outcomes are unrelated, so \textbf{between-study heterogeneity is
not estimable and none is reported}. All 169 estimates carry an interval. Of 141 on ratio scales,
\textbf{117 exclude the null in the harmful direction, 5 fall below it and 19 cross it}.}
"""
for k in range(2, 7):
    FOREST += "\n\\clearpage\n\\noindent\\includegraphics[width=\\linewidth,height=0.86\\textheight,keepaspectratio]{\\FIGDIR/f5_forest_%d.png}\n\\figcap{Effect estimates, panel %d of 6. Same caveats as panel 1.%s}\n" % (k, k, " Non-ratio estimates (\\%-change, mmHg, telomere T/S, z-scores, scale points) are drawn on their own axes; 28 of 169 estimates are on difference scales. The Hohhot CVD-visit estimate under high temperature, 30.96\\,\\% (30.86--31.05), carries an interval too narrow to be credible for a city time-series and should be read as a reporting error." if k == 6 else "")
s = s[:f_i] + FIGS.replace("FOREST_BLOCK", FOREST) + s[f_j:]

EMERG = r"""\section*{\sffamily\bfseries\color{Deep}Emerging, fading, and recurring}
\vspace{-1.5mm}{\color{Coral}\rule{\linewidth}{1.1pt}}\vspace{2.5mm}

\footnotesize
\textbf{Emerging.} \textbf{(i) Sensor networks as model inputs} --- assimilation into WRF-Chem, ML gap-filled
burden surfaces, population-weighted sensor siting (AirQo LOCATE for Kampala, Jinja, Nairobi and Lagos).
\textbf{(ii) Failure-mode metrology} --- extreme smoke, cold-weather logging failure (Strong Heart Air Study
PurpleAir SD cards), mineral dust, unit-to-unit transfer, housing self-heating, feed provenance (Luzon). Low-cost
sensor records ran 11, 12, 9, 5, 3 by week: the count peaked early, the quality of the questions rose late.
\textbf{(iii) Microenvironments} --- schools, subways, hospitality venues (78 Vietnamese venues, PM$_{2.5}$ GM 17.0
smoke-free vs 46.6\,$\mu$g\,m$^{-3}$ with smoking), kitchens (Haramaya 923 kitchens, rural 473 vs urban
80\,$\mu$g\,m$^{-3}$). \textbf{(iv) Sub-Saharan Africa} rose to 25 records, mostly sensor-based (Arba Minch, AirQo,
Ghana markets and mines, Nigerian PurpleAir).

\vspace{2mm}
\textbf{Fading.} \textbf{Number concentration} slipped from 4.4\,\% to 3.8\,\% of records after October's UFP
endpoints; no new UFP cohort matched the October dementia or kidney results. \textbf{Tier A} fell again (14
$\rightarrow$ 11\,\%), while preprints nearly doubled (33 $\rightarrow$ 58). \textbf{Neuro / mental health}
reached a weekly low of 3 records in W48.

\vspace{2mm}
\textbf{Recurring groups and venues.} The affiliation field now covers 461 of 650 records (first month it is
usable). Recurring first- or last-author institutions: Sun Yat-sen University 8, Peking University 7, Yonsei
University 5, Fudan, Johns Hopkins, USC and University of Washington 4 each, with Colorado State, IIT Bombay,
Mahidol, UC Irvine, Harvard Chan, Chiang Mai, Icahn Mount Sinai and Nankai at 3. These are institutional repeats
across different groups, not single investigator clusters; the AirQo/Makerere group (Kampala) is the one
sensing group with records in two November weeks (siting, W46; forecasting, W47). Venue concentration: \textit{Environ Pollut} 27 (two
journal spellings), Research Square 40, \textit{Atmosphere} 19, \textit{ACP} 19, \textit{Atmos Environ} 18,
\textit{Environ Res} 17, \textit{Front Public Health} 15, \textit{Atmos Pollut Res} 15, \textit{J Hazard Mater} 13,
\textit{ES\&T} 11, \textit{BMC Public Health} 11, \textit{AMT} 10. \textbf{Most-cited work is not reported}:
Scite returned a subscription error this run and citation counts on records weeks old measure indexing lag.
The month's highest-venue records: the Bihar network burden (\textit{Nat Commun}), the Delhi 49-site network
(\textit{PNAS}, 23 Nov) and Whitehall II troponin.

\clearpage

"""
e_i = s.index(r"\section*{\sffamily\bfseries\color{Deep}Emerging, fading, and recurring}")
e_j = s.index(r"% ------------------------------------------------------------------ trial watch")
s = s[:e_i] + EMERG + s[e_j:]

TRIALS = r"""% ------------------------------------------------------------------ trial watch
\section*{\sffamily\bfseries\color{Deep}Trial registry watch}
\vspace{-1.5mm}{\color{Coral}\rule{\linewidth}{1.1pt}}\vspace{2.5mm}

\footnotesize
Registry sweeps (ClinicalTrials.gov \texttt{LastUpdatePostDate} windows plus Amass TrialCore for WHO ICTRP
registries) ran through November in day or multi-day windows; \texttt{state/trials.json} held \textbf{36
trials} at month end, \textbf{16 first seen in November} --- the largest monthly intake of the watch, including two non-US
registrations from Amass (ACTRN12626001238369, ChiCTR2600134305). The intake is dominated by
\textbf{filtration and feedback}: REACT (NCT07914010; PurpleAir indicator light randomised, indoor sensor paired
to the nearest public outdoor sensor for infiltration), AIRWISE (NCT07539987; real-time PM feedback vs portable
cleaner in older adults, BP and HbA1c), classroom purifiers and school absence (NCT07119333), purifiers in heart
failure (NCT05230784), a placebo-controlled HEPA RCT in Australia, and the SICAS classroom HEPA RCT
(NCT05953233). Mechanistic registrations: cooking UFP (NCT07311967), UPRISE (UFP and micro/nanoplastics,
NCT07238608), PM$_{2.5}$--obesity--diet (NCT07924839), and statins against bushfire smoke (NCT07462715).

\vspace{1.5mm}
\textbf{What changed from October:} two registrations (REACT, AIRWISE) now make a \emph{measured} indoor PM stream
part of the intervention itself, which is the first time the watch has seen low-cost sensing inside a trial arm
rather than as an outcome. The published trial-class records (10 in 650) were led by the null Justa cookstove
ITT. The 11 December sweep (W50 window) returned nothing new.

\vspace{4mm}

"""
t_i = s.index(r"% ------------------------------------------------------------------ trial watch")
t_j = s.index(r"% -------------------------------------------------------------------- open gaps")
s = s[:t_i] + TRIALS + s[t_j:]

GAPS = r"""% -------------------------------------------------------------------- open gaps
\section*{\sffamily\bfseries\color{Deep}Open gaps and read on direction}
\vspace{-1.5mm}{\color{Coral}\rule{\linewidth}{1.1pt}}\vspace{2.5mm}

\begin{keybox}
{\sffamily\bfseries\footnotesize\color{Deep}Gaps in the literature}\\[1.2mm]
\footnotesize
\textbf{(i) No observed health association on a validated low-cost network.} Networks entered burden estimates
(Bihar) and model assimilation (Delhi), never the exposure side of an estimated association with an interval.
\textbf{(ii) Site-held-out validation is still rare}: one November record used spatially blocked or
leave-one-site-out validation; random splits remain the default.
\textbf{(iii) Reference uncertainty is still not propagated} (October's gap (ii), unchanged): expanded
uncertainties against gravimetry appeared (Arba Minch) but no paper carried reference bias into its reported
error.
\textbf{(iv) Coarse and dust PM}: PM$_{10}$ correction failed in Prague and in unit transfer; dust episodes vanish
after RH-based correction.
\textbf{(v) Increments}: 21\,\% of ratio estimates still carry no stated increment.
\end{keybox}

\vspace{2.5mm}

\begin{keybox}
{\sffamily\bfseries\footnotesize\color{Deep}Gaps and defects this pipeline creates}\\[1.2mm]
\footnotesize
\textbf{(i) Run continuity.} Scheduled runs stalled for 24--29 Nov and 30 Nov--3 Dec; both were backfilled day by
day with their own entry windows, and this monthly was built eleven days late (12 December run) after the 1 and
4 December runs hit usage limits. \textbf{(ii) Screening gap.} \texttt{\_screen\_0929.py} matches
\texttt{seen.json} only; rejected records resurface through Europe PMC and are caught by hand.
\textbf{(iii) Label maps.} Geo strings unmapped (Afghanistan, Honduras, Malta, Sri Lanka, Viet Nam, ``USA/EU'');
per-5\,$\mu$g\,m$^{-3}$ increments have no class; endpoint map uncapped (f2b omitted).
\textbf{(iv) Source legs.} OpenAlex HTTP harvester 403 (publication-date leg via the connector or public API
works); arXiv empty in window; Scite needs a subscription; Consensus not run.
\end{keybox}

\vspace{3mm}

\footnotesize
\textbf{Scoring October's predictions.} (1) \textit{A constituent- or number-resolved health estimate whose exposure
is measured rather than modelled} --- \textbf{partly met}. The Justa trial's exposure--response used six rounds of
measured personal and kitchen PM$_{2.5}$ and black carbon, and the rural Beijing panel measured personal BC (null);
both are household-air settings, and neither is an ambient speciation, CPC or network-absorption exposure.
(2) \textit{A sensor-calibration paper that propagates reference-instrument uncertainty into its reported error}
--- \textbf{not met}. Arba Minch reports expanded uncertainty against gravimetry and the Helsinki/Antwerp method
carries Monte Carlo uncertainty against one network reference, but neither abstract states a reference-bias term.
Reported LCS errors should still be read as lower bounds.

\vspace{1.5mm}
\textbf{Read on direction.} October ended with the measured quantity and the reference, not network density, as
the binding constraint. November answered from the sensing side: the field spent the month learning where
low-cost sensors fail and why (smoke, cold, dust, heat, provenance) and began to use them as inputs to models and
siting. The epidemiology has not yet taken them up; its measured exposures are personal samplers in household-air
studies. The bridge between the two is a single study design --- an observed association with an interval whose
exposure comes from a network validated site-held-out --- and it did not appear in November.
\textbf{Falsifiable predictions for December:}
(1) a health association with a confidence interval whose exposure is a calibrated low-cost network validated by
spatially held-out sites (not a burden estimate with borrowed risk functions); and
(2) a cohort or time-series that applies an explicit measurement-error correction (regression calibration, SIMEX or
a Bayesian error model) using co-located sensor or monitor validation data. If neither appears, the gap between
validated sensing and epidemiology should be read as structural, not a matter of time.

\clearpage

"""
g_i = s.index(r"% -------------------------------------------------------------------- open gaps")
g_j = s.index(r"% ==================================================================== DIGEST")
s = s[:g_i] + GAPS + s[g_j:]

rep(r"Pooled corpus register --- October 2026", r"Pooled corpus register --- November 2026")
cut(r"Pure aggregation over \texttt{state/corpus/2026-10-*.json}", r"\par}", r"""Pure aggregation over \texttt{state/corpus/2026-11-*.json} (30 daily issues, entry windows 1--30
November 2026, contiguous), \texttt{state/metrics.csv} and \texttt{state/trials.json}. No literature API was
re-queried and no DOI re-resolved; every record passed the DOI gate at daily-issue time. 650 records, 650
unique DOIs; tier mix 70 A, 234 B, 346 C. Figures are pooled re-renders of the daily set; the forest panels
catalogue estimates and do not pool them. Built on the 12 December run (owed since 30 November).
Abstracts remain the copyright of their respective publishers.""")
open("build/monthly.tex", "w").write(s); print("ok", len(s))
