# -*- coding: utf-8 -*-
HEAD = dict(long="29 November 2026", window="29 November 2026 (full day)", n=2, excl=13,
            bands=1, eff=1, tierA=1, meta=0)

SIGNAL = r"""{\sffamily\bfseries\small\color{Deep}In 61,678 older Indians, household PM$_{2.5}$ from biomass cooking averaged 130\,$\mu$g\,m$^{-3}$ against 54 outdoors, and total PM$_{2.5}$ was associated with lower cognition --- 0.04 lower per 61\,$\mu$g\,m$^{-3}$, about two years of ageing.}\\[1.4mm]
\footnotesize
\textit{Alzheimer's \& Dementia} (Adar, D'Souza, Zhang, Shaddick; University of Michigan with USC). The Longitudinal Aging Study in India baseline (2017--2019) and its dementia substudy (LASI-DAD, 29,299 participants) were linked to individual five-year outdoor, household and total PM$_{2.5}$ from India-specific models. Per SD of total PM$_{2.5}$ (61\,$\mu$g\,m$^{-3}$) the general cognition score was 0.04 lower (95\,\% CI 0.03--0.05); prevalent dementia was 4\,\% higher with a CI spanning the null ($-$4 to 13\,\%). Outdoor and household PM$_{2.5}$ were each independently associated.
\textbf{Where it is weak:} cross-sectional; household PM$_{2.5}$ is modelled, largely from fuel type, which tracks poverty, rurality and schooling --- the strongest confounders of a cognition score --- so residual confounding can carry the household term.
\textbf{Why it matters here:} the exposure that dominates the total is the one no outdoor network or satellite sees. In-home low-cost monitoring is the only practical way to replace a fuel-type model with a measured household concentration at this scale."""

CHANGED = [
r"""\textbf{A behavioural endpoint, thinly measured.} A bioRxiv fMRI study of 97 adults aged 55--89 (Temple University) reports that perceived social support moderates the association between long-term PM$_{2.5}$ and vulnerability to financial exploitation, with higher exposure going with greater vulnerability among the less supported. The abstract gives no PM$_{2.5}$ estimate, increment or exposure source; with 97 participants and several moderation tests, it is a hypothesis, not a finding.""",
r"""\textbf{A Sunday window.} Two of 15 screened records were admitted; Crossref contributed a single deposit, and the remainder were settled-dust metals, rainwater mercury, radon and off-topic Europe PMC creations. Six candidates first surfaced on 24--28 November and were kept on their earliest day.""",
r"""\textbf{Exposure basis (x1).} Both records are on the health side: one rests on modelled PM$_{2.5}$ (LASI) and one does not state how PM$_{2.5}$ was obtained. No measured exposure and no low-cost-sensor record today.""",
]

CONT = r"""The 23 November issue closed the previous run. This issue was built on the \textbf{1 December 02:52 UTC (20:52 CST, 30 November) run}; the 30 November 05:00 UTC slot fired about 22 hours late. Before 22:00 CST the newest buildable day is 29 November, so this run owes the six dailies \textbf{24--29 November} plus the W48 weekly (22--28 November, filed under Saturday 28 November); this is the newest of the six. \textbf{29 November is covered in full.} The cross-day candidate set removed 6 records already assigned to 24--28 November. The November monthly falls due on 30 November (buildable from 22:00 CST that day). OpenAlex returned HTTP 403 on the harvester leg; the OpenAlex, alphaXiv, bioRxiv/medRxiv and Wiley Scholar Gateway connectors were not available on this session, and Scite and Consensus were not run."""

CAPS = {
"f1_subtopics": r"""Subtopic assignment of the 2 records: both neuro/mental health (LASI cognition and dementia; the fMRI financial-vulnerability preprint). The other nine bands are empty today.""",
"f2_design_endpoint": r"""Left --- architecture: both records are cross-sectional. Right --- endpoints: general cognition / dementia and neural reward response / financial-exploitation vulnerability, one each.""",
"f3_metric_geography": r"""Left --- particle metric: PM$_{2.5}$ only for both records. Right --- geography: South Asia 1 (India, LASI) and North America 1 (the Temple University fMRI sample).""",
"f6_lifecourse": r"""Life-course windows. Working-age adulthood carries one record (LASI adults aged 45 and over for cognition); older adults two (LASI-DAD participants aged 60 and over, and the fMRI sample aged 55--89).""",
"f4_heatmap": r"""Subtopic $\times$ study architecture: a single cell, neuro/mental health $\times$ cross-sectional, holding both records.""",
}

FOREST = r"""\noindent\begin{minipage}{\linewidth}\includegraphics[width=\linewidth]{\FIGDIR/f5_forest.png}
\figcap{Difference scale, a single estimate: general cognition score per SD (61\,$\mu$g\,m$^{-3}$) of modelled five-year total (outdoor plus household) PM$_{2.5}$, LASI baseline (n\,=\,61,678), $-$0.04 ($-$0.05 to $-$0.03). The dementia estimate (+4\,\%, $-$4 to 13\,\%) is reported on an unstated scale and is not plotted.}\end{minipage}"""

X1NOTE = ""

PROV = r"""Entry window \textbf{29 November 2026}, single day (Sunday). Harvester legs: \textbf{PubMed} health \textbf{5}, sensing \textbf{0}; \textbf{Europe PMC} \textbf{16} (1 AGRICOLA retro-index record dropped); \textbf{Crossref by ISSN} \textbf{1}; \textbf{arXiv} nothing in window; \textbf{OpenAlex} HTTP 403 on the harvester leg. 21 unique after cross-source dedupe, none already carried. PubMed connector (EDAT 23--29 November, health and instrumentation axes; \texttt{\_conn\_1130.py}) bucketed 1 PMID to 29 November, already in the set. Cross-day set (\texttt{\_xday\_1130.py}): 6 records already assigned to an earlier day $\rightarrow$ \textbf{15 screened}. Abstracts: efetch filled 4 of 4; 3 records carry no abstract.
OpenAlex, alphaXiv, bioRxiv/medRxiv and Wiley Scholar Gateway connectors were not available on this session; \textbf{Scite} retraction check and Consensus not run.
\textbf{2 admitted}, \textbf{13 rejected} with logged reasons (\texttt{\_rej\_1130\_29.py}). Affiliations from PubMed XML and Crossref (\texttt{\_aff\_1120b.py}) for both records.
\textbf{Trial watch 24--30 November:} ClinicalTrials.gov \texttt{search\_trials} by LastUpdatePostDate 3 hits --- REACT (NCT07914010, UC Berkeley, carried; now recruiting, PurpleAir indoor monitors with air cleaners in Bayview Hunters Point), and two new; Amass TrialCore 25 records by last-update date. \textbf{4 new in total:} NCT07462715 Statins Against Bushfire Smoke (Menzies Institute, Phase 4, n\,=\,100, cross-over order-randomised smoke vs filtered-air exposure on atorvastatin or placebo); NCT05953233 School Inner City Air Study (classroom-randomised active vs sham HEPA cleaners, n\,=\,200, respiratory viral exposure and infection); NCT07670117 HAIQU (hospital aerosol biosensor with building-management risk software, n\,=\,850); NCT07523659 (Shenyang and Shenzhen, climate and air pollution and physical activity, observational, n\,=\,124). EP-PARTICLES and THREAT already carried. \texttt{trials.json} now 36 trials across 51 windows.
Abstracts remain the copyright of their publishers."""
