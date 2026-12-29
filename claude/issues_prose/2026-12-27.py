# -*- coding: utf-8 -*-
HEAD = dict(long="27 December 2026", window="27 December 2026 (full day)", n=2, excl=11,
            bands=2, eff=1, tierA=1, meta=0)

SIGNAL = r"""{\sffamily\bfseries\small\color{Deep}A 600-patient sham-controlled HEPA trial in heart failure is three-quarters enrolled in India, and its causal claim will rest on how indoor PM$_{2.5}$ is measured in each home.}\\[1.4mm]
\footnotesize
\textit{Am.\ Heart\ J.} PURI-HF randomises adults with HFrEF (EF $\le$40\,\%) in three Indian cities to a HEPA purifier or a sham filter for 12 months; primary outcome change in 6-minute walk distance; secondary hospitalisation, mortality, blood pressure and quality of life; causal mediation through the change in PM$_{2.5}$; 459 of 600 enrolled by 24 November 2026 (NCT05230784).
\textbf{Where it is weak:} protocol only; the abstract does not state the indoor PM$_{2.5}$ monitoring method on which the mediation analysis depends.
\textbf{Why it matters here:} a 600-home trial with mediation by measured PM is, in practice, a low-cost indoor monitoring deployment; its sensor QA will decide how interpretable the mediation result is."""

CHANGED = [
r"""\textbf{Sunday after Christmas: two records.} 17 candidates, four already assigned to earlier days; two admitted. No sensing-axis deposits, no OpenAlex additions.""",
r"""\textbf{Outcome-wide case-crossover in the oldest old.} Nagano adults $\ge$75\,y, 190,177 admissions: per 10\,$\mu$g/m$^3$ PM$_{2.5}$ at lag 0--1, respiratory admissions $+4.20\,\%$ (1.99--6.46); infectious and skin associations only at non-prespecified lags (\textit{Environ.\ Health Prev.\ Med.}).""",
r"""\textbf{Exposure basis (x1).} Both health records rest on measured PM$_{2.5}$: area-level regulatory monitors in Nagano and, provisionally, low-cost indoor monitoring in PURI-HF.""",
]

CONT = r"""Built on the \textbf{28 December 2026} run (17:22 CST); 27 December is the newest buildable day before 22:00 CST. Records were assigned to their earliest day across 22--27 December (\texttt{\_xday\_1228.py}). \textbf{27 December is covered in full}; the window is holiday-thin."""

CAPS = {
"f1_subtopics": r"""Subtopic assignment of the 2 records: cardiovascular \& metabolic 1 (PURI-HF) and other clinical endpoints 1 (Nagano outcome-wide admissions).""",
"f2_design_endpoint": r"""Left --- architecture: one acute observational study (case-crossover) and one trial / intervention (PURI-HF protocol). Right --- two singleton endpoints.""",
"f3_metric_geography": r"""Left --- particle metric: PM$_{2.5}$ only for both records. Right --- geography: East Asia excluding China 1 (Japan) and South Asia 1 (India).""",
"f6_lifecourse": r"""Life-course windows. Working-age adults one record (HFrEF adults in PURI-HF); older adults one (Nagano, aged 75 and over).""",
"f4_heatmap": r"""Subtopic $\times$ study architecture: two singleton cells.""",
}

FOREST = r"""\noindent\begin{minipage}{\linewidth}\includegraphics[width=\linewidth]{\FIGDIR/f5_forest.png}
\figcap{One estimate: respiratory admissions $+4.20\,\%$ (1.99--6.46) per 10\,$\mu$g/m$^3$ PM$_{2.5}$, lag 0--1, Nagano adults aged 75 and over.}\end{minipage}"""

PROV = r"""Entry window \textbf{27 December 2026}, single day (Sunday). Harvester legs: \textbf{PubMed} health \textbf{4}, sensing \textbf{0}; \textbf{Europe PMC} \textbf{4}; \textbf{Crossref by ISSN} \textbf{9}; arXiv no record in window; OpenAlex HTTP harvester 403 (known). \textbf{PubMed connector} (EDAT 22--27 Dec; \texttt{\_conn\_1228.py}): 2 PMIDs bucketed to 27 Dec, 0 appended. \textbf{OpenAlex} publication-date leg (sensing 1, health 8): 0 appended. 17 screened; 4 earlier-day duplicates removed $\rightarrow$ \textbf{13 candidates}. Abstracts: efetch filled 4 of 4.
\textbf{2 admitted}, \textbf{11 rejected} with logged reasons (\texttt{\_rej\_1228\_27.py}). Affiliations: Nagano record from OpenAlex; PURI-HF affiliation not returned by OpenAlex (left blank). Trial watch for 22--27 December is reported in the W52 weekly. Consensus, alphaXiv, Wiley, Scite and scholar/paper-search cross-checks not run for this window.
Abstracts remain the copyright of their publishers."""
