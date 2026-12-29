# -*- coding: utf-8 -*-
import os, collections, textwrap, math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle
from corpus import PAPERS, EFFECTS
_S, _E = os.environ.get("PMRW_START"), os.environ.get("PMRW_END")
PERIODWORD = ("this period" if (_S and _E) else "today")
PERIODWORD_OF = ("the period" if (_S and _E) else "today")
# Rollups pool an order of magnitude more records than a daily issue. Figures sized for
# 11-18 records collapse into unreadable label soup at 270, so every canvas and every
# font scales up when a date range is set.
BIG = bool(_S and _E)
FS  = (lambda x: round(x * 1.35, 1)) if BIG else (lambda x: x)
SZ  = (lambda w, h: (w * 1.30, h * 1.55)) if BIG else (lambda w, h: (w, h))


try:
    from corpus import LIFECOURSE
except ImportError:
    LIFECOURSE = None

OUT = os.environ.get("PMRW_FIGDIR") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig")
os.makedirs(OUT, exist_ok=True)

# ---------------------------------------------------------------- palette
INK    = "#14262E"
SLATE  = "#4A6572"
PAPER  = "#FBF9F5"
GRID   = "#D9D3C9"
TEAL   = "#1F7A8C"
DEEP   = "#0F4C5C"
AMBER  = "#E3A008"
CORAL  = "#D1495B"
VIOLET = "#6A5B9E"
SAGE   = "#6FA287"
CLAY   = "#B5643C"
SKY    = "#4FA3C4"
MUSK   = "#8A7E72"

SEQ = [DEEP, TEAL, SKY, SAGE, AMBER, CLAY, CORAL, VIOLET, MUSK, SLATE]

# fixed subtopic -> colour map, identical to BANDCOL in mktable.py so a given
# subtopic keeps its colour across every issue
SUBCOL = {
    "Neuro / mental health": DEEP,
    "Cardiovascular & metabolic": TEAL,
    "Reproductive & developmental": SKY,
    "Respiratory & allergic": SAGE,
    "Mechanistic toxicology": VIOLET,
    "Occupational & indoor": CLAY,
    "Sensing, forecasting & instrumentation": AMBER,
    "Exposure assessment & modelling": MUSK,
    "Burden, policy & mitigation": CORAL,
    "Other clinical endpoints": SLATE,
}

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9 * (1.3 if BIG else 1.0),
    "axes.edgecolor": SLATE,
    "axes.labelcolor": INK,
    "axes.titlecolor": INK,
    "axes.titlesize": 10.5 * (1.3 if BIG else 1.0),
    "axes.titleweight": "bold",
    "axes.linewidth": 0.8,
    "xtick.color": SLATE,
    "ytick.color": SLATE,
    "text.color": INK,
    "figure.facecolor": PAPER,
    "axes.facecolor": PAPER,
    "savefig.facecolor": PAPER,
    "savefig.dpi": 240 if BIG else 200,
    "legend.frameon": False,
})

def save(fig, name):
    fig.savefig(os.path.join(OUT, name), dpi=300, bbox_inches="tight", pad_inches=0.14)
    plt.close(fig)

def despine(ax, keep=("left", "bottom")):
    for s in ("top", "right", "left", "bottom"):
        ax.spines[s].set_visible(s in keep)

# ---------------------------------------------------------------- 1. subtopics
counts = collections.Counter(p["sub"] for p in PAPERS)
items = counts.most_common()
labels = [k for k, _ in items][::-1]
vals   = [v for _, v in items][::-1]
cols   = [SUBCOL.get(k, SLATE) for k in labels]

fig, ax = plt.subplots(figsize=SZ(7.4, 3.5))
y = np.arange(len(labels))
ax.barh(y, vals, color=cols, height=0.66, zorder=3)
for yi, v in zip(y, vals):
    ax.text(v + 0.13, yi, str(v), va="center", ha="left", fontsize=FS(9),
            fontweight="bold", color=INK)
ax.set_yticks(y); ax.set_yticklabels(labels, fontsize=FS(8.6))
ax.set_xlim(0, max(vals) + 1.1)
ax.set_xlabel("Number of records")
ax.set_title("Subtopic distribution of %s corpus" % ("the period's" if (_S and _E) else "today's"))
ax.xaxis.grid(True, color=GRID, lw=0.7, zorder=0)
ax.set_axisbelow(True)
despine(ax, keep=("bottom",))
ax.tick_params(axis="y", length=0)
save(fig, "f1_subtopics.png")


# ---------------------------------------------------------------- 2. design donut + tier bar
design_group = {
    # 2026-12-11 run (10 Dec issue)
    "Interrupted time-series": "Observational - time-series",
    "Qualitative interview study": "Observational - cross-sectional",
    # 2026-09-18 (evening recovery run): eight labels coined with the records that
    # carry them, per the standing rule. Four of the five measurement-campaign keys
    # are precursor/absorption monitoring rather than PM mass -- they still belong in
    # "Measurement campaign", which is a design bucket, not a pollutant bucket.
    "Animal exposure study + in vitro receptor overexpression": "Experimental / toxicology",
    "Community passive-sampler campaign + PMF source apportionment": "Measurement campaign",
    "Cross-sectional cohort imaging + weighted quantile sum regression": "Observational - cross-sectional",
    "Field observations + box model + thermodynamic equilibrium": "Modelling / inventory",
    "Multi-year aethalometer monitoring + source apportionment": "Measurement campaign",
    "Multi-year urban VOC monitoring": "Measurement campaign",
    "Seasonal emissions measurement campaign": "Measurement campaign",
    "Year-long regional tracer measurements + box model": "Measurement campaign",
    # 2026-08-31: nine labels coined this issue. Added in the same edit that wrote
    # them onto records, per the standing rule.
    "Machine-learning exposure model + meta-analysis + risk index": "Modelling / inventory",
    "Mechanistic indoor fate and exposure model": "Modelling / inventory",
    "Prospective cohort (mixtures) + omics mediation": "Observational - cohort",
    "Gradient-boosting model + SHAP interpretability": "Modelling / inventory",
    "Programme-level synthesis of exposure-model comparisons": "Review / synthesis",
    "Portable sensor monitoring campaign": "Measurement campaign",
    "Prospective cohort + trajectory clustering": "Observational - cohort",
    "Multi-country quota survey + exposure linkage": "Observational - cross-sectional",
    "Born-Oppenheimer molecular dynamics + metadynamics": "Chamber / laboratory",
    "Global chemistry-climate tracer simulation": "Modelling / inventory",
    "Perspective / evidence synthesis": "Review / synthesis",
    "Animal inhalation exposure + dosimetry": "Experimental / toxicology",
    "Aerosol flow reactor + model implementation": "Chamber / laboratory",
    # 2026-08-30: six labels coined this issue. Added in the same edit that wrote
    # them onto records, per the standing rule.
    "Animal exposure study": "Experimental / toxicology",
    "Birth cohort + weighted quantile sum regression": "Observational - cohort",
    "Sensor co-location + regression / echo-state network calibration": "Sensor co-location",
    "Sensor co-location + seasonal MLR calibration": "Sensor co-location",
    "Sensor co-location + LSTM sequence calibration": "Sensor co-location",
    "Sensor-network event analysis (lake-breeze compositing)": "Measurement campaign",
    "Systematic review + random-effects meta-analysis": "Review / synthesis",
    "Case-crossover": "Observational - acute",
    "Panel study": "Observational - acute",
    "Prospective cohort": "Observational - cohort",
    # added 2026-09-19 with the APPLE Bangalore record. A published protocol has a real
    # study architecture even though it reports no result, so it belongs with the cohorts
    # in f2 rather than in "Metadata only" (which means the record itself is unreadable).
    # The absence of a finding is carried by the tier-C label and the entry text, not by
    # the design bucket.
    "Study protocol": "Observational - cohort",
    "Prospective cohort (mixtures)": "Observational - cohort",
    "Nationwide cohort": "Observational - cohort",
    "Registry cohort + geospatial": "Observational - cohort",
    "Cross-sectional (multistage)": "Observational - cross-sectional",
    "Ecological panel": "Ecological",
    "GBD secondary analysis": "Ecological",
    "Emission inventory": "Modelling / inventory",
    "Deep-learning model": "Modelling / inventory",
    "CTM + mobility integration": "Modelling / inventory",
    "Narrative review": "Review / synthesis",
    "Critical review": "Review / synthesis",
    "Review + risk economics": "Review / synthesis",
    "Umbrella review / meta-analysis": "Review / synthesis",
    "In vitro + organoid + murine": "Experimental / toxicology",
    "Real-ambient murine + co-culture": "Experimental / toxicology",
    "Controlled exposure (ecotox)": "Experimental / toxicology",
    "Bench / device experiment": "Experimental / toxicology",
    "RCT process evaluation": "Trial / intervention",
    "Field measurement": "Measurement campaign",
    "Real-time sensor campaign": "Measurement campaign",
    "Observational exposure study": "Measurement campaign",
    "Repeated-measures biomarker": "Measurement campaign",
    "Scoping review": "Review / synthesis",
    "Commentary / methods letter": "Review / synthesis",
    "Retrospective clinical series": "Observational - cross-sectional",
    "Retrospective cohort": "Observational - cohort",
    "In vitro (cell lines)": "Experimental / toxicology",
    "Murine inhalation exposure": "Experimental / toxicology",
    "Supersite observation": "Measurement campaign",
    "Environmental surveillance campaign": "Measurement campaign",
    "Dispersion model + soil sampling": "Modelling / inventory",
    # added 2026-08-10: the diagnostic fired for the 9th time, and this run was the
    # worst yet -- 12 of 16 records fell through to "Other / mixed", which made the f2
    # left panel report nothing. Every design label written on a record this issue is
    # now mapped. The lesson the log has recorded three times: writing a NEW design
    # string on a record silently breaks f2 unless it is added here in the same edit.
    "Mobile monitoring campaign": "Measurement campaign",
    "Network deployment / data descriptor": "Measurement campaign",
    "Deposition sampling": "Measurement campaign",
    "Method review": "Review / synthesis",
    "Mechanistic review": "Review / synthesis",
    "Source-apportionment method": "Modelling / inventory",
    "Algorithm development": "Modelling / inventory",
    "Chemical transport modelling": "Modelling / inventory",
    "Spatial regression (GWR)": "Modelling / inventory",
    "Animal model": "Experimental / toxicology",
    "Cross-sectional + prediction model": "Observational - cross-sectional",
    "Retrospective time series": "Observational - acute",
    # added 2026-08-05: the diagnostic fired again, this time because canonical GROUP
    # names were being written straight onto records. Identity self-maps make a group
    # name a legal design label, so the map is closed under its own output.
    "Modelling / inventory": "Modelling / inventory",
    "Measurement campaign": "Measurement campaign",
    "Review / synthesis": "Review / synthesis",
    "Experimental / toxicology": "Experimental / toxicology",
    "Observational - acute": "Observational - acute",
    "Observational - cohort": "Observational - cohort",
    "Observational - cross-sectional": "Observational - cross-sectional",
    "Ecological": "Ecological",
    "Trial / intervention": "Trial / intervention",
    "Spatial analysis / GIS": "Modelling / inventory",
    "Time-series / case-crossover": "Observational - acute",
    # added 2026-08-07 - 6th recurrence of the unmapped-design fall-through
    "Distributed-lag time-series": "Observational - acute",
    "Burden estimation (GBD)": "Modelling / inventory",
    "Satellite remote sensing": "Modelling / inventory",
    "Monitoring-record analysis": "Measurement campaign",
    "Sensor deployment (pilot)": "Measurement campaign",
    "Biomonitoring transplant": "Measurement campaign",
    "Cross-sectional survey": "Observational - cross-sectional",
    "Toxicological (in vitro)": "Experimental / toxicology",
    "Materials / filtration": "Chamber / laboratory",
    "Literature review": "Tool / software",
    "Spatial econometric model": "Modelling / inventory",
    "Bayesian + geospatial regression": "Modelling / inventory",
    "Cross-sectional imaging": "Observational - cross-sectional",
    "Time-series": "Observational - acute",
    "Physical exposure model": "Modelling / inventory",
    "Machine-learning model": "Modelling / inventory",
    "Source apportionment": "Measurement campaign",
    "Sensor co-location": "Measurement campaign",
    "Chamber sensor evaluation": "Measurement campaign",
    "Proxy validation vs personal exposure": "Measurement campaign",
    "Exposome-wide association": "Observational - cross-sectional",
    "Case-control": "Observational - cross-sectional",
    "Autopsy tissue analysis": "Chamber / laboratory",
    # 2026-11-04 run, with the records that use them
    "Comparative risk assessment": "Modelling / inventory",
    "Cross-sectional study": "Observational - cross-sectional",
    "In vitro cell exposure": "Experimental / toxicology",
    "Instrument development and laboratory validation": "Chamber / laboratory",
    "Longitudinal case study of a sensor deployment": "Measurement campaign",
    "Metadata only: invited discussion of a data-fusion paper": "Metadata only",
    "Metadata only: no abstract in Crossref at issue time": "Metadata only",
    "Multi-site monitoring campaign": "Measurement campaign",
    "Pilot field measurement": "Measurement campaign",
    "Prediction model development (prospective cohort)": "Observational - cohort",
    "Statistical analysis of monitoring data": "Measurement campaign",
    # added 2026-08-24, in the same edit as the records that use them (13th recurrence
    # of the unmapped-design class, and the first run where the guard was in place
    # *before* the labels were written rather than after).
    "Field campaign + LES modelling": "Measurement campaign",
    "Kinetic model + data reanalysis": "Modelling / inventory",
    "Animal + in vitro + human cohort": "Experimental / toxicology",
    "Ex vivo perfused organ": "Experimental / toxicology",
    "Satellite retrieval evaluation": "Modelling / inventory",
    "Chemical transport model": "Modelling / inventory",
    # added 2026-08-01 with the Crossref by-journal leg: instrumentation designs
    # were all falling through to "Other / mixed", which collapsed the architecture
    # donut to a single slice on an issue that had four distinct architectures.
    "Field co-location + chamber": "Measurement campaign",
    "Chamber co-location, AutoML calibration": "Measurement campaign",
    "Multi-instrument field evaluation": "Measurement campaign",
    "Network deployment + field evaluation": "Measurement campaign",
    "Proof-of-concept deployment": "Measurement campaign",
    "Chamber emission characterisation": "Experimental / toxicology",
    "Simulation (system-level)": "Modelling / inventory",
    "LUR model comparison": "Modelling / inventory",
    "Design resampling + cohort analysis": "Modelling / inventory",
    "CTM simulation + source attribution": "Modelling / inventory",
    "Kinetic model + field validation": "Modelling / inventory",
    "Systematic review (PRISMA)": "Review / synthesis",
    "Mapping review": "Review / synthesis",
    "Cross-sectional (cohort baseline)": "Observational - cross-sectional",
    "Cross-sectional (multistage)": "Observational - cross-sectional",
    "Registry cohort, FE models": "Observational - cohort",
    "Registry cohort + geospatial": "Observational - cohort",
    "Prospective birth cohort": "Observational - cohort",
    "Ecological panel, fixed effects": "Observational - ecological",
    "Ecological panel": "Observational - ecological",
    # added 2026-08-03: the 1 Aug fix covered the instrumentation designs that existed
    # then, but an issue whose corpus is 41% instrumentation exposed eleven more that
    # still fell through. Proofing caught it because the donut AND the f4 heatmap both
    # collapsed to a single "Other / mixed" column, which made two figures worthless.
    "Software / tool description": "Tool / software",
    "Methods / near-road field data": "Measurement campaign",
    "Laboratory metrology": "Chamber / laboratory",
    "Controlled chamber factorial": "Chamber / laboratory",
    "Chamber co-location, AutoML calibration": "Chamber / laboratory",
    "Release-recapture field experiment": "Measurement campaign",
    "Multi-site co-location evaluation": "Measurement campaign",
    "Calibration model comparison": "Measurement campaign",
    "Spatial cross-validation, operational network": "Measurement campaign",
    "Mechanistic correction framework": "Modelling / inventory",
    "Model intercomparison": "Modelling / inventory",
    "Exposure assessment + in vitro": "Experimental / toxicology",
    # added 2026-08-09 - 8th recurrence. Two instrument-development papers (a
    # photoacoustic-scattering spectrometer, a 3D-printed virtual impactor) are
    # CFD/design + prototype + bench validation, which is neither a co-location nor a
    # toxicology experiment. "Laboratory metrology" already maps here; this is the
    # design-side sibling of it, not a new group.
    "Instrument development": "Chamber / laboratory",
    # honest fall-through for records surfaced without an abstract: they get their
    # own slice rather than being silently pooled with characterised designs
    "Metadata only (no abstract)": "Metadata only",
    # added 2026-09-10 with the brake-wear SO2 uptake record: a bench
    # heterogeneous-kinetics experiment, not a smog chamber and not metrology.
    "Heterogeneous kinetics experiment": "Chamber / laboratory",
    # added 2026-09-11 with the Japanese intergenerational mortality record, which
    # runs a case-crossover leg for acute effects and a DiD leg for chronic ones.
    "Case-crossover + difference-in-differences": "Observational - cohort",
    "Comparative field monitoring (built environment)": "Measurement campaign",
    # added 2026-08-05: ALL 13 records fell through to "Other / mixed" on this run,
    # the third recurrence of this failure class (01, 02, 03 Aug). The root cause is
    # that an unmapped design was SILENT - only a rendered figure revealed it. The
    # print below makes it loud, exactly as GEO already does.
    "Field campaign / remote sensing": "Measurement campaign",
    "Field campaign / shipborne": "Measurement campaign",
    "Method / algorithm": "Modelling / inventory",
    "Review / synthesis": "Review / synthesis",
    "Theory / simulation": "Modelling / inventory",
    "Emission inventory / decomposition": "Modelling / inventory",
    "Vehicle emission experiment": "Chamber / laboratory",
    "Animal experiment": "Experimental / toxicology",
    "Animal + in vitro": "Experimental / toxicology",
    "Cohort": "Observational - cohort",
    "Cohort (secondary trial analysis)": "Observational - cohort",
    # added 2026-08-08 - 7th recurrence. A single new granular label (a pre/post
    # curriculum evaluation) is enough to trip the diagnostic; the closure below only
    # protects group names, not new leaf labels.
    "Educational intervention": "Trial / intervention",
    # added 2026-08-22 - 9th recurrence, three labels in one issue. All three are
    # existing groups reached by a new granular name, not new kinds of study.
    "Satellite + chemical transport model": "Modelling / inventory",
    "Burden / economic model": "Modelling / inventory",
    "Ecological / spatial": "Observational - ecological",
    # Latent since first use: "In vitro exposure" is already on two corpus records and
    # has been silently landing in "Other / mixed" on every issue and rollup that
    # included them. It is the same kind of study as "In vitro (cell lines)".
    "In vitro exposure": "Experimental / toxicology",
    # Two more latent ones surfaced by the 16-22 Aug weekly pool, i.e. they were silent
    # on the daily issue that wrote them and only became visible at rollup scale.
    "In vitro organ-on-chip": "Experimental / toxicology",
    "Health impact model": "Modelling / inventory",
    # added 2026-08-23 (12th recurrence). Five of nine records on a single issue fell
    # through, which put "Other / mixed" at the top of the donut on a day whose whole
    # point was architectural diversity. Two of the five -- "Systematic review" and
    # "Burden estimation" -- are bare variants of names already in the map with a
    # parenthetical ("(PRISMA)", "(GBD)"), i.e. exactly the near-miss class that keeps
    # recurring. The fall-through is now a hard build failure, see below.
    "Field study": "Measurement campaign",
    "Observational + ML": "Measurement campaign",
    "Chamber + aircraft": "Chamber / laboratory",
    "Systematic review": "Review / synthesis",
    "Burden estimation": "Modelling / inventory",
    # added 2026-09-21, in the same edit as the records that carry them. Thirteen
    # labels, which is the largest single-issue batch since 23 Aug -- an 18-record
    # issue drawn from four legs will coin new granular names. None of them is a new
    # kind of study; all thirteen reach an existing group. Note the five
    # abstract-less records were NOT given bespoke "Metadata only - <topic>" labels:
    # they use the canonical "Metadata only (no abstract)" so they pool into one
    # honest slice instead of fragmenting the donut into five singletons.
    "Community-based longitudinal cohort, linear mixed-effects": "Observational - cohort",
    "Population-wide administrative linkage, cross-sectional": "Observational - cross-sectional",
    "Intensive field campaign, PMF source apportionment": "Measurement campaign",
    "Multi-year satellite and ground observational synthesis": "Measurement campaign",
    "Operational NWP sensitivity experiments with observational evaluation": "Modelling / inventory",
    "Eddy covariance flux measurement, method development": "Measurement campaign",
    "Narrative synthesis of randomized controlled trials": "Review / synthesis",
    "Ecological momentary assessment with mobile sensing, multimodal deep learning": "Observational - acute",
    "Repeated field measurement with CFD simulation": "Measurement campaign",
    "Laboratory formulation and mechanism study with underground field trial": "Chamber / laboratory",
    "Materials synthesis and bench filtration characterization": "Chamber / laboratory",
    "Materials synthesis with simulated dynamic filtration testing": "Chamber / laboratory",
    "In vitro long-read transcriptomics, dose-response": "Experimental / toxicology",
}
# DEFECT, found 2026-08-22: "Literature review" mapped to "Tool / software", which is
# not a plausible typo of "Review / synthesis" -- it put a review in the software slice
# of f2a for as long as it has been in the corpus (one record, 2026-08-06). Corrected
# here rather than in the dict above so the correction is visible in a diff.
design_group["Literature review"] = "Review / synthesis"
# 2026-08-25 issue: design strings written in the same edit as the records that use them,
# per the guard added on 22 Aug.
design_group.update({
    "Year-long co-location field evaluation": "Measurement campaign",
    "Benchmark / forecasting model comparison": "Modelling / inventory",
    "Chemical transport model evaluation": "Modelling / inventory",
    "Ecological cross-sectional, copula tail dependence": "Ecological",
    "Direct-measurement field campaign": "Measurement campaign",
    "Community cross-sectional + USEPA HQ": "Observational - cross-sectional",
    "DLNM + geographically-temporally weighted regression": "Observational - acute",
    "Systematic review & meta-analysis": "Review / synthesis",
    "Mechanistic review": "Review / synthesis",
    "Repeated-measures panel, 24 h indoor monitoring": "Observational - acute",
    "Time-stratified case-crossover": "Observational - acute",
    "Multi-location time-series": "Observational - acute",   # 2026-10-16
    "Time-series (GAM) with mixture models": "Observational - acute",   # 2026-10-16
    "Ecological / registry analysis": "Observational - ecological",   # 2026-10-16
    "Integrative review": "Review / synthesis",   # 2026-10-16
    "Commentary": "Review / synthesis",   # 2026-10-16
    "Theoretical / optical modelling": "Modelling / inventory",   # 2026-10-16
    "Nested case-control": "Observational - cross-sectional",   # 2026-10-16 (case-control grouped as in 557)
    "Multi-omics regional evidence synthesis": "Review / synthesis",
    "Seasonal field sampling + filtration test": "Measurement campaign",
    "Case-control study": "Observational - cross-sectional",   # 2026-10-16b (as Nested case-control)
    "Delphi consensus": "Review / synthesis",   # 2026-10-16b
    "Case-cohort study": "Observational - cohort",   # 2026-10-22
    "Statistical methods (simulation + application)": "Modelling / inventory",   # 2026-10-22
    "Web review": "Review / synthesis",   # 2026-10-16b
    "Instrument evaluation": "Measurement campaign",   # 2026-10-16b (network-wide AERONET record)
    "Laboratory + field measurement": "Chamber / laboratory",   # 2026-10-16b
    "Laboratory measurement": "Chamber / laboratory",   # 2026-10-16b
})
# 2026-09-14 issue: sixteen labels coined this issue, added in the same edit that wrote
# them onto records, per the standing rule. The diagnostic fired on all sixteen because
# this day's corpus is instrument- and atmospheric-chemistry-heavy and the existing map
# was built for clinical epidemiology.
design_group.update({
    "Matched difference-in-differences, satellite AOD": "Modelling / inventory",
    "Numerical / CFD instrument model": "Modelling / inventory",
    "Co-location calibration campaign": "Sensor co-location",
    "Ablation study, time-based validation": "Sensor co-location",
    "Spaceborne HSRL case study with trajectory modelling": "Measurement campaign",
    "Repeated-measures monitoring, mixed-effects models": "Measurement campaign",
    "Long-term continuous sensing plus targeted chemical sampling": "Measurement campaign",
    "Systematic synthesis with inhalation hazard prioritisation": "Review / synthesis",
    "Cross-sectional typology construction, PCA and rank correlation": "Observational - cross-sectional",
    "Physical emission model, numerical sensitivity analysis": "Modelling / inventory",
    "Satellite time-series analysis": "Modelling / inventory",
    "Controlled burn plus 29 m3 chamber ageing, PTR-MS": "Chamber / laboratory",
    "Descriptive burden analysis, GBD 2021": "Ecological",
    "Spatial statistics plus BenMAP health impact assessment": "Modelling / inventory",
    "Systematic review and three-level random-effects meta-analysis": "Review / synthesis",
    "Narrative review, technical and toxicological": "Review / synthesis",
})
# 2026-08-26 issue.
design_group.update({
    "Interlaboratory comparison": "Measurement campaign",
    "Field campaign": "Measurement campaign",
    "Prospective birth cohort": "Observational - cohort",
    "Prospective birth cohort (mixtures)": "Observational - cohort",
    "Real-ambient murine + cell model": "Experimental / toxicology",
    "Multi-omics animal consortium": "Experimental / toxicology",
    "Time-series (generalized additive model)": "Observational - acute",
    "Ecological (GLOBOCAN secondary analysis)": "Ecological",
    "Regulatory coding framework": "Modelling / inventory",
})
# 2026-09-07 issue. Seventeen labels coined this issue -- the whole set fell through
# to "Other / mixed" on the first plots.py run and the f2 diagnostic caught it.
# Added in the same edit that wrote them onto records, per the standing rule.
# Note the three platform labels: a UAV, a tethered balloon and a mobile-vs-fixed
# co-measurement are all measurement campaigns, not "sensor co-location" -- that
# bucket is reserved for a low-cost node evaluated against a reference instrument,
# which is a different claim from a vertical or spatial survey.
design_group.update({
    "Analytical method validation": "Experimental / toxicology",
    "Birth cohort + multi-omics": "Observational - cohort",
    "Citizen-science sampling": "Measurement campaign",
    "Cross-sectional + ML": "Observational - cross-sectional",
    "Deep-learning forecasting": "Modelling / inventory",
    "Event-based monitoring": "Measurement campaign",
    "In silico + in vitro": "Experimental / toxicology",
    "Laboratory sampler validation": "Chamber / laboratory",
    "Mobile vs fixed co-measurement": "Measurement campaign",
    "Multi-city indoor survey": "Measurement campaign",
    "Network monitoring + burden": "Measurement campaign",
    "Randomised crossover chamber": "Chamber / laboratory",
    "Regional CTM evaluation": "Modelling / inventory",
    "School-based cross-sectional": "Observational - cross-sectional",
    "Sub-km CTM development": "Modelling / inventory",
    "Tethered-balloon profiling": "Measurement campaign",
    "UAV instrument deployment": "Measurement campaign",
})
# 2026-08-28 issue.
design_group.update({
    "Animal model (chronic instillation)": "Experimental / toxicology",
    "Bioaerosol monitoring campaign": "Measurement campaign",
    "Controlled wave-channel experiment": "Experimental / toxicology",
    "Cross-sectional environmental survey": "Measurement campaign",
    "Cross-sectional population survey": "Observational - cross-sectional",
    "Ecological geospatial linkage": "Ecological",
    "Field campaign, single-particle instrumentation": "Measurement campaign",
    "Filter sampling + composition": "Measurement campaign",
    "Integrated emission-air quality-health modelling": "Modelling / inventory",
    "Laboratory instrument development": "Experimental / toxicology",
    "Metric development + retrospective application": "Modelling / inventory",
    "Network deployment + statistical model": "Measurement campaign",
    "Prospective cohort (CHARLS)": "Observational - cohort",
    "Quasi-experimental (difference-in-differences)": "Ecological",
    "Satellite-surface fusion, machine learning": "Modelling / inventory",
    "Time-stratified case-crossover + DLNM": "Observational - acute",
    "Cross-sectional survey": "Observational - cross-sectional",
})
# 2026-08-29 issue.
design_group.update({
    "Continuous IEQ monitoring + supervised classification": "Measurement campaign",
    "Cross-sectional time-activity survey": "Observational - cross-sectional",
    "Human tissue multi-omics (transcriptome/proteome/metabolome)": "Experimental / toxicology",
    "Comprehensive review": "Review / synthesis",
    "Consensus position statement": "Review / synthesis",
    "Retrospective cross-sectional (health screening)": "Observational - cross-sectional",
    # found by the W35 rollup: written on a 2026-08-25 record without a mapping
    "CTM evaluation against observation-based counterfactuals (COVID-19 emission shift)":
        "Modelling / inventory",
})
# 2026-09-02 issue.
design_group.update({
    "Mendelian randomisation + TWAS": "Modelling / inventory",
})
# 2026-09-18 issue. Five labels written in the same edit as the records that use them.
# "Self-controlled design" is the one the archive genuinely lacked: it carried
# "Case-crossover" and "Time-stratified case-crossover" but no self-controlled design
# applied to a *long-term* (2-year average) exposure, which is what the Nat Commun
# wildfire record is. It groups with the acute designs because the identification
# strategy is the same within-person contrast, not because the exposure window is short.
design_group.update({
    "Self-controlled design": "Observational - acute",
    "Long-term indoor monitoring campaign": "Measurement campaign",
    "Panel study with ambulatory EEG": "Observational - acute",
    "Cross-sectional (comparative community)": "Observational - cross-sectional",
    "Integrative transcriptomics + murine validation": "Experimental / toxicology",
    "Perspective / framework proposal": "Review / synthesis",
})
# 2026-09-01 issue.
design_group.update({
    "Aircraft measurement campaign": "Measurement campaign",
    "Multi-platform observation synthesis": "Measurement campaign",
    "Smog chamber experiment": "Experimental / toxicology",
    "Exposure model (secondary data)": "Modelling / inventory",
    "Prospective birth cohort + DLNM": "Observational - cohort",
    "Prospective cohort + in vitro screening": "Observational - cohort",
    "Twin-pair longitudinal comparison": "Observational - cohort",
})
# 2026-09-03 issue. Written in the same edit as the records that use them. Fourteen
# labels at once because this issue is the widest-architecture one the watch has run
# (23 distinct design strings over 38 records); without these, f2 and the f4 heatmap
# would have put 21 of 38 records into "Other / mixed" and said nothing.
design_group.update({
    "Sensor co-location / calibration": "Measurement campaign",
    "Field emission-factor campaign": "Measurement campaign",
    "Remote sensing / lidar retrieval": "Measurement campaign",
    "Long-term field measurement campaign": "Measurement campaign",
    "Personal exposure monitoring + in vitro": "Measurement campaign",
    "Data-fusion / ML surrogate model": "Modelling / inventory",
    "Integrated assessment modelling": "Modelling / inventory",
    "Narrative / critical review": "Review / synthesis",
    "Systematic review / meta-analysis": "Review / synthesis",
    "Biomonitoring + in vitro": "Experimental / toxicology",
    "Prospective cohort (registry linkage)": "Observational - cohort",
    "Prospective cohort + PCA": "Observational - cohort",
    "Retrospective cohort + DLNM": "Observational - cohort",
    "Case-control (registry)": "Observational - cross-sectional",
})
# Close design_group under its own output. The 2026-08-05 fix added self-maps for the
# nine group names in use that day but left four uncovered; a record written with one of
# those four would have fallen through to "Other / mixed" (5th recurrence of the same
# defect). Generated rather than hand-listed so the closure cannot drift again.
# 2026-09-08 issue: three design strings written in the same edit as the records that
# use them, per the standing rule that a NEW design label is mapped in the same commit.
# `Metadata only (no abstract)` already existed and carries seven records this issue.
design_group.update({
    "Image-feature regression proxy": "Modelling / inventory",
    "Seasonal indoor-outdoor monitoring + LMM": "Measurement campaign",
    "Regression kriging map product": "Modelling / inventory",
})
# 2026-09-09 issue: seven design strings written in the same edit as the records that use
# them. Two are trial designs the map genuinely lacked -- the archive had
# "RCT process evaluation" but no plain cluster-randomised trial and no trial *protocol*,
# and this issue carries one of each. A protocol is a Trial / intervention record that
# reports no result, which f2's tier bar already separates via tier B.
design_group.update({
    "Cluster-randomised controlled trial": "Trial / intervention",
    "Cluster-randomised trial protocol": "Trial / intervention",
    "Geographic ecological momentary assessment": "Observational - cross-sectional",
    "Personal exposure monitoring + panel spirometry": "Observational - acute",
    "Causal ML on monitoring records": "Modelling / inventory",
    "Seasonal prediction framework": "Modelling / inventory",
    "Mesoscale simulation + campaign validation": "Modelling / inventory",
    "Matched case-control + DLNM": "Observational - cross-sectional",
})
# 2026-09-12 issue: only TWO new labels, because 16 of the 21 records were deliberately
# written onto design strings the map already owned (Multi-instrument field evaluation,
# Prospective cohort (mixtures), Case-control (registry), Satellite remote sensing,
# Data-fusion / ML surrogate model, Toxicological (in vitro), ...). That is the right
# default: the fall-through defect recurred five times precisely because every issue
# invented fresh wording for designs the archive already had a canonical name for.
# Canonicalise on write; only register a label when no existing one is honest.
design_group.update({
    "Birth-cohort sub-study with indoor measurement": "Observational - cohort",
    "Personal monitoring + microenvironment model": "Measurement campaign",
})
# Added 2026-09-13. Two designs with no honest existing label: surgical-specimen
# particle biomonitoring (not imaging, not in vitro, not a cohort follow-up), and
# ethnographic fieldwork on air-pollution activism (a Review label would have filed
# primary qualitative data as secondary synthesis). Everything else in this issue
# reused an archive label, per the canonicalise-on-write rule above.
design_group.update({
    "Prospective tissue biomonitoring series": "Observational - cross-sectional",
    "Qualitative / ethnographic study": "Observational - cross-sectional",
})
# 2026-09-15: one new label. The Nat Microbiol pneumococcal study fits no archive design
# -- it is neither a cohort nor an acute time-series but a Bayesian spatiotemporal model
# over 19 years of national surveillance jointly with 4,350 pathogen genomes, and the
# estimand is a lag structure that varies by serotype. Filing it under "Ecological panel"
# would have hidden the genomic stratification that is the whole result. Every other
# record this issue reused an archive label, per the canonicalise-on-write rule above.
design_group.update({
    "Bayesian spatiotemporal model": "Modelling / inventory",
})
# 2026-09-16: five new labels, four of them because the causal-inference wing of the
# burden literature has no archive label that survives contact with the method. An
# instrumental-variable time-series pooled by random-effects meta-analysis and an
# augmented synthetic control with ML weather normalisation are both quasi-experimental
# designs over routinely collected data, but filing either under the existing
# "Quasi-experimental (difference-in-differences)" would assert a DiD estimand that
# neither paper uses; "Ecological" is the honest group for both. "Theoretical / physical
# model" is the first purely analytical derivation in the archive -- no data are
# generated, only evaluated against published observations -- and belongs with
# Modelling / inventory rather than with any measurement group. "Randomised controlled
# trial" is the plain label the archive somehow lacked: it held
# "Cluster-randomised controlled trial" and "Randomised crossover chamber" but not the
# unqualified parallel-arm case. "Biomonitoring + source apportionment" pairs a passive
# biological sampler with receptor modelling and is a measurement campaign at heart.
design_group.update({
    "Instrumental-variable time-series + random-effects meta-analysis": "Ecological",
    "Augmented synthetic control + weather normalisation": "Ecological",
    "Theoretical / physical model": "Modelling / inventory",
    "Randomised controlled trial": "Trial / intervention",
    "Biomonitoring + source apportionment": "Measurement campaign",
})
# 2026-09-17 issue: three design strings written in the same edit as the records that
# use them. Only three, because the other fourteen labels this issue were rewritten to
# reuse names the archive already owned -- the 2026-09-15 log's "invented fresh wording
# for designs the archive already had a canonical name for" failure, caught before the
# build this time by diffing the issue's design set against design_group up front.
design_group.update({
    "Adaptive mobile-robot sampling + CFD validation": "Measurement campaign",
    "Repeated-measures cohort + metabolite mediation": "Observational - cohort",
    "Multi-city time-series + random-effects meta-analysis": "Observational - acute",
})
# 2026-09-20 issue. One coined label, plus a latent defect found while diffing this
# issue's design set against the map: eight archived records (2026-08 onward) carry the
# bare string "Metadata only" rather than the canonical "Metadata only (no abstract)",
# and the bare form was never mapped, so it has been falling through to "Other / mixed"
# in every f2a since. Alias it rather than rewriting the archived records, so the
# historical corpus stays byte-stable and the correction is visible in this diff.
design_group.update({
    "Instrumental-variable panel analysis": "Ecological",
    "Metadata only": "Metadata only",
})

# 2026-09-30 issue: three coined labels, the rest of the issue reuses archived names.
design_group.update({
    "Cohort proteomics + mediation + Mendelian randomization": "Observational - cohort",
    "Statistical model": "Modelling / inventory",
    "Test-cycle development + dynamometer testing": "Chamber / laboratory",
})

# 2026-12-05 issue: two coined labels. "Satellite trend analysis" covers the two MAIAC
# AOD trend records (South Indian Peninsula, Babylon) and "Health impact assessment"
# the mobile-monitoring source-to-health framework; both are model-derived rather than
# measured outcomes, so they group with modelling/inventory.
design_group.update({
    "Satellite trend analysis": "Modelling / inventory",
    "Health impact assessment": "Modelling / inventory",
})

design_group.update({v: v for v in set(design_group.values())})

# added 2026-09-23 with the records that use it: a CFD dust-field study validated
# against a 1:4 scaled physical model. Sibling of "Numerical / CFD instrument model".
design_group.update({
    "CFD simulation + scaled-model validation": "Modelling / inventory",
})
# 2026-10-02 (1 Oct issue): cell-culture-only toxicology record (corneal spheroids).
design_group.update({
    "In vitro": "Experimental / toxicology",
})
# 2026-10-07 run (3 Oct issue): engine-bench emissions record; two-sample MR without TWAS.
# 2026-10-09 run (7 Oct issue): quasi-experimental policy evaluation on observed series.
design_group.update({
    "Difference-in-differences evaluation": "Observational - ecological",
})
# 2026-10-09 run (4 Oct issue): qualitative process evaluation nested in a filtration RCT.
design_group.update({
    "Qualitative study (within RCT)": "Review / synthesis",
})
design_group.update({
    "Engine dynamometer testing": "Chamber / laboratory",
    "Two-sample Mendelian randomisation": "Modelling / inventory",
})

# 2026-10-19 run (17-18 Oct issues): six coined labels written with their records.
design_group.update({
    "Distributed-lag panel deconvolution": "Observational - ecological",
    "Passive-sampler network campaign": "Measurement campaign",
    "Microbiome mediation analysis": "Observational - cross-sectional",
    "Randomised crossover trial": "Trial / intervention",
    "Cross-sectional (occupational)": "Observational - cross-sectional",
    "Spectroscopic calibration-transfer study": "Measurement campaign",
    # added 2026-10-21 (20 Oct issue)
    "Chemical-transport modelling": "Modelling / inventory",
    "Cross-sectional (birth cohort)": "Observational - cross-sectional",
    "Intervention field trial (non-randomised)": "Trial / intervention",
    "Reanalysis / inventory analysis": "Modelling / inventory",
})

# 2026-11-04 run (3 Nov issue): fifteen labels coined this issue, added in the same edit
# that writes them onto records, per the standing rule. "Letter to the editor" joins
# Review / synthesis: it is commentary on published work and asserts no primary design.
design_group.update({
    "Data assimilation experiment": "Modelling / inventory",
    "Chemical-transport modelling with Bayesian inversion": "Modelling / inventory",
    "Pilot field measurement with health-impact modelling": "Measurement campaign",
    "Personal monitoring campaign": "Measurement campaign",
    "Paired indoor sampling campaign": "Measurement campaign",
    "Multi-year lidar measurement campaign": "Measurement campaign",
    "Fine-grid monitoring campaign with CFD": "Measurement campaign",
    "Source-isolated emission test": "Chamber / laboratory",
    "Animal knockout experiment": "Experimental / toxicology",
    "Animal multigenerational inhalation experiment": "Experimental / toxicology",
    "Airborne retrieval algorithm development": "Modelling / inventory",
    "Machine-learning model development": "Modelling / inventory",
    "Model development and operational evaluation": "Modelling / inventory",
    "Methodological simulation with applied case study": "Modelling / inventory",
    "Letter to the editor": "Review / synthesis",
})

# 2026-11-10 run: labels new in the 6-9 Nov backfill (inserted before the unmapped check).
design_group.update({
    "Randomised double-blind crossover controlled exposure": "Trial / intervention",
    "Panel study (repeated measures)": "Observational - acute",
    "In vivo mouse + 3D follicle culture": "Experimental / toxicology",
    "Ex vivo primary cells + CRISPR + humanised mouse": "Experimental / toxicology",
    "Time-series (quasi-Poisson GAM)": "Observational - acute",
    "Time-series (DLNM, quasi-Poisson)": "Observational - acute",
    "Prospective cohort + proteomic mediation": "Observational - cohort",
    "Cross-sectional (clinical cohort)": "Observational - cross-sectional",
    "Multi-cohort meta-analysis": "Review / synthesis",
    "Cross-sectional experimental (fear conditioning + fMRI)": "Observational - cross-sectional",
    "In vivo rat exposure": "Experimental / toxicology",
    "Quasi-experimental difference-in-differences": "Trial / intervention",
    "Personal and indoor exposure campaign": "Measurement campaign",
    "Cross-sectional population-weighted exposure": "Modelling / inventory",
    "Methodological simulation on mobility data": "Modelling / inventory",
    "Laboratory sampler-media development": "Chamber / laboratory",
    "Bioaerosol sampling campaign (preprint)": "Measurement campaign",
    "Protocol (cross-sectional)": "Review / synthesis",
    "Measurement campaign (GAW station)": "Measurement campaign",
    "Measurement campaign + back-trajectory": "Measurement campaign",
    "Engineering control device test": "Chamber / laboratory",
    "Paired intervention pilot": "Trial / intervention",
    "Mixed methods (registry survey + interviews)": "Observational - cross-sectional",
})

design_group.update({
    'Animal exposure study + in vitro': 'Experimental / toxicology',
    'Cohort (cross-sectional analysis)': 'Observational - cross-sectional',
    'Cross-sectional (machine learning)': 'Observational - cross-sectional',
    'Cross-sectional post-occupancy evaluation': 'Measurement campaign',
    'Data reconstruction (ML)': 'Modelling / inventory',
    'Ecological cross-country analysis': 'Observational - ecological',
    'Emissions scenario modelling': 'Modelling / inventory',
    'Episode analysis (observations + CAMx)': 'Modelling / inventory',
    'Exposure model (ML, satellite-fused)': 'Modelling / inventory',
    'Field instrument evaluation': 'Sensor co-location',
    'Field measurement + in vitro': 'Experimental / toxicology',
    'Filter-free online composition + source apportionment': 'Measurement campaign',
    'Laboratory filter development': 'Chamber / laboratory',
    'Metadata only - no abstract available': 'Metadata only',
    'Methods development (network QA)': 'Tool / software',
    'Observational evaluation': 'Measurement campaign',
    'Process modelling': 'Modelling / inventory',
    'Randomized crossover measurement': 'Trial / intervention',
    'Sensor evaluation (co-location)': 'Sensor co-location',
    'Systematic review + network meta-analysis': 'Review / synthesis',
    'Time series': 'Observational - acute',
})  # 2026-11-17
design_group.update({
    'Animal inhalation experiment': 'Experimental / toxicology',
    'Randomised controlled trial (follow-up)': 'Trial / intervention',
    'Time-series (distributed lag non-linear)': 'Observational - acute',
    'Time-series (generalised linear model)': 'Observational - acute',
})  # 2026-11-17
design_group.update({
    'Burden of disease (GBD)': 'Modelling / inventory',
    'Episode analysis (observations + model)': 'Modelling / inventory',
    'Bibliometric analysis': 'Review / synthesis',
    'Cross-sectional': 'Observational - cross-sectional',
})  # 2026-11-17
_design_unmapped = set()
def dgrp(d):
    if d not in design_group:
        _design_unmapped.add(d)
    g = design_group.get(d, "Other / mixed")
    # 2026-11-01: one ecological group (was split "Ecological" / "Observational - ecological")
    return "Observational - ecological" if g == "Ecological" else g
dg = collections.Counter(dgrp(p["design"]) for p in PAPERS)
# DEFECT CLASS CLOSED 2026-08-23. This fall-through has now been logged twelve times.
# Every previous fix added map entries and left the diagnostic as a print() at the very
# bottom of the file, where it is invisible under two pdflatex passes -- so the next
# unmapped label shipped a wrong figure again. Fail the build at the point of use
# instead: a figure that silently mislabels the corpus is worse than a build that stops.
if _design_unmapped:
    raise SystemExit(
        "f2: design label(s) not in design_group, so they would be drawn as "
        "'Other / mixed': %s\nAdd them to design_group in plots.py in the same edit "
        "that writes them onto a record." % sorted(_design_unmapped))
dg_items = dg.most_common()

# Endpoint labels drifted across issues (Cognitive / Neurological / Neuro-cognitive were
# all in use). Canonicalise before counting, otherwise a rollup splits one endpoint across
# three bars and the tail becomes unreadable. This is label normalisation only - no record
# changes subtopic.
ENDPOINT_CANON = {
    "Cognitive": "Neuro / cognitive", "Neurological": "Neuro / cognitive",
    "Mental health": "Neuro / mental health", "Neuro / behaviour": "Neuro / mental health",
    "Respiratory / allergic": "Respiratory", "Respiratory infection": "Respiratory",
    "Allergy": "Respiratory",
    "Oncological": "Oncologic", "Carcinogenic risk": "Oncologic",
    "None (monitoring)": "No health endpoint", "Not applicable": "No health endpoint",
    "Monitoring capacity": "No health endpoint", "Aerosol chemistry": "No health endpoint",
    "Source / policy": "No health endpoint", "Emissions / policy": "No health endpoint",
    "Hepatic / metabolic": "Metabolic",
    "Renal": "Other clinical", "Gastrointestinal": "Other clinical",
    "Ocular": "Other clinical", "Auditory": "Other clinical", "Sleep": "Other clinical",
    "Oral health": "Other clinical", "Surgical / mortality": "Other clinical",
    "Developmental / oxidative": "Reproductive", "Placental": "Reproductive",
    "Endocrine / puberty": "Reproductive",
    "Infectious surveillance": "Other clinical",
    # added 2026-08-03
    "None (monitoring)": "No health endpoint",
    "Epigenetic ageing": "Epigenetic ageing",
    "Toxicological (in vitro)": "Toxicological (in vitro)",
    # added 2026-09-13: two organ systems with no bar of their own, folded into
    # "Other clinical" rather than each opening a single-record category.
    "Dermatological": "Other clinical",
    "Immune / mucosal": "Other clinical",
    # added 2026-09-21. This axis is a CATEGORY axis, and these four records had been
    # written with the study's full outcome list as the endpoint string. Unmapped, they
    # passed through verbatim: "Asthma and COPD symptoms, peak flow, quality of life,
    # spirometry" is 62 characters, the wspace compensation caps at 1.05, and the label
    # grew straight out of its own axes and printed across the architecture donut in the
    # left panel. Folded onto the categories they belong to rather than opening four
    # single-record bars. The wrap added below is the belt to this braces: a future
    # unmapped long label is now clipped instead of colliding.
    "Asthma and COPD symptoms, peak flow, quality of life, spirometry": "Respiratory",
    "Ultrasound fetal growth trajectories": "Reproductive",
    "Momentary self-reported stress": "Neuro / mental health",
    "Isoform-level transcriptome remodelling": "Toxicological (in vitro)",
}
def canon_ep(e):
    """Canonicalise an endpoint label.

    2026-08-16: the exact-key map missed the whole `None (...)` family --
    `None (exposure)`, `None (instrument)`, `None (emissions)`, `None (algorithm)`,
    `None (modelling)`, `None (aerosol chemistry)` and singular/plural variants, 35
    records in total. Every one of them means "this record measured particles, not
    people", so f2b understated its own largest bar and the 9-11 Aug issues rendered
    a 0 for a category that actually held 7, 6 and 8 records. Exact key first, then a
    prefix rule so a new parenthetical variant cannot reintroduce the same hole.
    """
    if e in ENDPOINT_CANON:
        return ENDPOINT_CANON[e]
    if (e or "").strip().lower().startswith("none"):
        return "No health endpoint"
    return e

ep = collections.Counter(canon_ep(p["endpoint"]) for p in PAPERS)

# The right panel's y-tick labels grow leftwards out of its own axes. With a fixed
# wspace they run over ax1's legend once an endpoint label is long ("Oxidative stress
# (in vitro proxy)"), which is what happened in the first weekly build. Scale the gap
# with the longest label instead of pinning it.
_eplab = max((len(k) for k in ep), default=10)
# 2026-09-25: the donut legend also grows rightwards past ax1 when an architecture label is
# long ("Experimental / toxicology  (2)", 29 chars) and collided with a 22-char endpoint
# label ("Sensor bias / accuracy") at the bottom of ax2. Widen the gap for that too.
_lglab = max((len("%s  (%d)" % (k, v)) for k, v in dg_items), default=10)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=SZ(9.0, max(4.3, 0.30 * len(ep) + 1.6)),
                               gridspec_kw={"width_ratios": [1.0, 1.0],
                                            "wspace": min(1.20, 0.42 + 0.021 * max(0, _eplab - 16)
                                                          + 0.03 * max(0, _lglab - 26))})
w = [v for _, v in dg_items]
lab = [k for k, _ in dg_items]
wedges, _ = ax1.pie(w, colors=SEQ[:len(w)], startangle=90, radius=0.86,
                    wedgeprops=dict(width=0.36, edgecolor=PAPER, linewidth=1.6))
ax1.text(0, 0.08, str(sum(w)), ha="center", va="center", fontsize=FS(20),
         fontweight="bold", color=DEEP)
ax1.text(0, -0.14, "records", ha="center", va="center", fontsize=FS(8.0), color=SLATE)
ax1.legend(wedges, [f"{l}  ({v})" for l, v in zip(lab, w)],
           loc="upper center", bbox_to_anchor=(0.5, -0.02), fontsize=FS(7.0), ncol=2,
           handlelength=1.0, handletextpad=0.5, columnspacing=1.2)
ax1.set_title("Study architecture", pad=2)


ep_items = sorted(ep.items(), key=lambda kv: kv[1])
# Defensive wrap, added 2026-09-21 alongside the four ENDPOINT_CANON entries that
# caused the collision. Canonicalising fixes the labels we know about; this makes an
# unmapped long label degrade to two wrapped lines (then an ellipsis) instead of
# printing across the neighbouring panel, which is how the defect reached a proof.
def _epwrap(k, width=30):
    lines = textwrap.wrap(str(k), width) or [str(k)]
    if len(lines) > 2:
        lines = lines[:2]
        lines[1] = lines[1][:width - 1].rstrip(" ,;-") + "…"
    return "\n".join(lines)

ax2.barh([_epwrap(k) for k, _ in ep_items], [v for _, v in ep_items],
         color=[SEQ[i % len(SEQ)] for i in range(len(ep_items))][::-1],
         height=0.62, zorder=3)
for i, (_, v) in enumerate(ep_items):
    ax2.text(v + max(ep.values()) * 0.018, i, str(v), va="center", fontsize=FS(8.4),
             fontweight="bold", color=INK)
ax2.set_xlim(0, max(ep.values()) + 1)
ax2.set_xlabel("Records")
ax2.set_title("Health endpoint / organ system", pad=2)
ax2.xaxis.grid(True, color=GRID, lw=0.7, zorder=0); ax2.set_axisbelow(True)
despine(ax2, keep=("bottom",)); ax2.tick_params(axis="y", length=0)
ax2.tick_params(axis="y", labelsize=FS(8.2))
save(fig, "f2_design_endpoint.png")

# Split versions of the same two panels. The combined figure is the right shape for a
# daily, where both panels are small; in a rollup the architecture donut is squeezed to a
# quarter of the text width while the endpoint bar list runs to 18 rows, so the page ends
# up with a wide band of whitespace beside the donut. Emitting the panels separately lets
# a rollup template place each one where it actually fits. Same data, same colours.
# Wide-and-short so the panel fits in the whitespace under a trend figure rather than
# forcing its own page: donut left, legend as a single column to its right.
_fa, _axa = plt.subplots(figsize=SZ(8.6, 3.5))
_w, _ = _axa.pie(w, colors=SEQ[:len(w)], startangle=90, radius=1.0,
                 wedgeprops=dict(width=0.40, edgecolor=PAPER, linewidth=1.8))
_axa.text(0, 0.09, str(sum(w)), ha="center", va="center", fontsize=FS(22),
          fontweight="bold", color=DEEP)
_axa.text(0, -0.17, "records", ha="center", va="center", fontsize=FS(9.5), color=SLATE)
_axa.legend(_w, [f"{l}  ({v})" for l, v in zip(lab, w)],
            loc="center left", bbox_to_anchor=(0.92, 0.5), fontsize=FS(8.0),
            ncol=2 if len(lab) > 6 else 1,
            handlelength=1.0, handletextpad=0.5, labelspacing=0.48, columnspacing=1.1,
            frameon=False)
_axa.set_title("Study architecture", pad=6)
save(_fa, "f2a_architecture.png")

_fb, _axb = plt.subplots(figsize=SZ(9.0, max(3.4, 0.30 * len(ep) + 1.1)))
_axb.barh([k for k, _ in ep_items], [v for _, v in ep_items],
          color=[SEQ[i % len(SEQ)] for i in range(len(ep_items))][::-1],
          height=0.66, zorder=3)
for i, (_, v) in enumerate(ep_items):
    _axb.text(v + max(ep.values()) * 0.015, i, str(v), va="center", fontsize=FS(9.0),
              fontweight="bold", color=INK)
_axb.set_xlim(0, max(ep.values()) + 1)
_axb.set_xlabel("Records")
_axb.set_title("Health endpoint / organ system", pad=6)
_axb.xaxis.grid(True, color=GRID, lw=0.7, zorder=0); _axb.set_axisbelow(True)
despine(_axb, keep=("bottom",)); _axb.tick_params(axis="y", length=0)
_axb.tick_params(axis="y", labelsize=FS(9.0))
save(_fb, "f2b_endpoint.png")

# ---------------------------------------------------------------- 3. PM metric + geography
def pmclass(s):
    """Single-label particle-metric class.

    Mass-concentration bins are tested first because when a record reports both a
    regulated mass metric and an instrument-side quantity, the mass metric is the
    dominant contribution. Everything below the mass bins was added 2026-08-10:
    the 08-09 run log recorded that absorption/scattering coefficient, aerodynamic
    diameter class, hygroscopicity and size-resolved oxidative potential all fell
    through to "PM (unspeciated) / emissions", which on a 67%-measurement corpus
    made the f3 left panel uninformative. Six of today's sixteen records are
    instrument-side, so the fallback is no longer acceptable.
    """
    # Normalise hyphens to spaces before matching. Without this, "Heavy-metal content
    # of PM" missed the "heavy metal" needle on 2026-08-10 and fell through to the
    # unspeciated bucket -- the same silent-fall-through class as the design map.
    s = s.lower().replace("-", " ").replace("/", " / ")
    if "ultrafine" in s: return "Ultrafine / nanoscale"
    if "bioaerosol" in s or "seed" in s: return "Bioaerosol / coarse"
    if "settleable" in s or "respirable dust" in s: return "Settleable / respirable dust"
    if "pm2.5" in s and "pm10" in s: return "PM2.5 + PM10 jointly"
    if "pm2.5" in s: return "PM2.5 only"
    if "pm10" in s: return "PM10 only"
    # ---- instrument-side quantities (added 2026-08-10) --------------------------
    if any(w in s for w in ("absorption", "scattering", "extinction", "optical",
                            "lidar", "aod", "aerosol optical", "vertical profile",
                            "aerosol layer", "backscatter")):
        return "Optical properties (abs./scat.)"
    if any(w in s for w in ("size distribution", "aerodynamic diameter", "number size",
                            "particle size", "size-resolved", "size resolved",
                            "hygroscop", "kappa")):
        return "Size-resolved / number dist."
    if any(w in s for w in ("heavy metal", "black carbon", "elemental", "speciat",
                            "oxidative potential", "microparticle", "microplastic",
                            "chemical composition", "trace element")):
        return "Composition / speciation"
    if any(w in s for w in ("index", "cai", "aqi", "multi-pollutant", "multipollutant")):
        return "Composite air-quality index"
    return "PM (unspeciated) / emissions"

pmc = collections.Counter(pmclass(p["pm"]) for p in PAPERS)
geo_group = {
    "China": "China", "China / India": "China", "USA": "North America",
    "Canada": "North America", "Germany": "Europe", "Spain": "Europe",
    "UK": "Europe", "EU-27": "Europe", "Global": "Global / multi-region",
    "MENA": "Middle East & N. Africa", "South Korea": "East Asia (ex-China)",
    "Japan": "East Asia (ex-China)", "Colombia": "Latin America",
    "Brazil": "Latin America", "Argentina": "Latin America", "Australia": "Oceania",
    "Thailand": "Southeast Asia", "Vietnam": "Southeast Asia",
    "Ghana": "Sub-Saharan Africa", "Uganda": "Sub-Saharan Africa",
    "Cote d'Ivoire": "Sub-Saharan Africa",
    "Nigeria": "Sub-Saharan Africa", "Kenya": "Sub-Saharan Africa",
    "Ethiopia": "Sub-Saharan Africa",
    "DR Congo": "Sub-Saharan Africa",
    "Poland": "Europe", "Romania": "Europe", "Netherlands": "Europe",
    "Slovakia": "Europe", "Italy": "Europe",
    "Turkiye": "Middle East & N. Africa", "India": "South Asia",
    "South Africa": "Sub-Saharan Africa", "Mexico": "Latin America",
    "Lebanon": "Middle East & N. Africa", "Bangladesh": "South Asia",
    "Angola": "Sub-Saharan Africa", "Chile": "Latin America",  # 2026-09-29
    "Sierra Leone": "Sub-Saharan Africa",  # 2026-12-01 (26 Nov issue)
    "Cameroon": "Sub-Saharan Africa", "Ukraine": "Europe",  # 2026-12-28 (23 Dec issue)
    "Mozambique": "Sub-Saharan Africa",  # 2026-12-04 (2 Dec issue)
    "Burkina Faso": "Sub-Saharan Africa", "Croatia": "Europe", "Middle East": "Middle East & N. Africa",  # 2026-10-02
    "Gambia": "Sub-Saharan Africa",  # 2026-10-16
    "Peru": "Latin America",  # 2026-10-16b
    "North Macedonia": "Europe",  # 2026-10-16
    "Russia (European)": "Europe",  # 2026-10-21: Saint Petersburg; Russia is not mapped as a whole (transcontinental)
    "United Arab Emirates": "Middle East & N. Africa",  # 2026-10-16
    "Greenland": "North America",  # 2026-09-29, geographic not political binning
    "Sri Lanka": "South Asia",  # 2026-08-30: fell through to Global / multi-region
    "Kazakhstan": "Central Asia", "Uzbekistan": "Central Asia", "Greece": "Europe", "Bulgaria": "Europe",
    "Norway": "Europe", "Taiwan": "East Asia (ex-China)",
    "Czech Republic": "Europe", "The Gambia / Kenya / Mozambique": "Sub-Saharan Africa",
    "Iran": "Middle East & N. Africa", "France": "Europe", "Italy": "Europe",
    "Denmark": "Europe", "Europe": "Europe", "Kenya": "Sub-Saharan Africa",
    # added 2026-08-05 from the printed-unmapped list
    "Philippines": "Southeast Asia", "Indonesia": "Southeast Asia",
    "Malaysia": "Southeast Asia", "Singapore": "Southeast Asia",
    "Arctic Ocean": "Polar / remote marine", "Antarctica": "Polar / remote marine",
    # added 2026-09-01: aircraft campaign over remote tropical ocean, and a
    # basin-scale dust study whose sites are all northern-Mediterranean European.
    "Indo-Pacific": "Polar / remote marine", "Mediterranean": "Europe",
    "Southern Ocean": "Polar / remote marine",
    # added 2026-08-05: continental group names used directly as a record's geo
    "East Asia": "East Asia (ex-China)", "South Asia": "South Asia",
    "North America": "North America", "Multi-country": "Global / multi-region",
    # added 2026-08-23. A record naming two countries ("United States + Germany", a US
    # airborne campaign plus a Julich chamber campaign) resolved to North America via the
    # "united states" substring rule, silently dropping the second leg. Keys like this
    # must be named explicitly and land in the multi-region bucket, because there is no
    # honest single-country bar for them. Same failure mode as the 17 Aug Pakistan hop.
    "United States + Germany": "Global / multi-region",
    # added 2026-08-17. "Sweden" had no key and no needle, so the Swedish COVID
    # case-crossover would have fallen to the unmapped bucket. "Pakistan" resolved
    # to the right GROUP only by routing through the ("pakistan","India") needle,
    # which is correct in outcome and misleading to read; name it directly.
    "Sweden": "Europe", "Finland": "Europe", "Pakistan": "South Asia",
    # added 2026-08-22 alongside the needles below
    "Cambodia": "Southeast Asia", "Albania": "Europe",
    # added 2026-09-10: Cyprus (AMT dust typing), Tanzania (rural house-design
    # indoor PM trial) and Kuwait (university tobacco-smoke survey) were all real
    # study sites with no needle, and without these three they inflate the
    # Global / multi-region bar -- the 2026-08-03 failure mode.
    "Cyprus": "Middle East & N. Africa", "Tanzania": "Sub-Saharan Africa",
    "Kuwait": "Middle East & N. Africa",
    # added 2026-09-24 from the unmapped diagnostic (Kathmandu hybrid network, Jordan network).
    "Nepal": "South Asia", "Jordan": "Middle East & N. Africa",
    "Iraq": "Middle East & N. Africa",
    # added 2026-09-12: Benin (Cotonou-Lake Nokoue-Porto-Novo 1 km screening corridor)
    # and Lithuania (Vilnius grey-green XGBoost-SHAP). Both are single real study sites;
    # unmapped they would have pushed the Global / multi-region bar from 7 to 9 and made
    # an unusually well-localised day look unlocatable.
    "Benin": "Sub-Saharan Africa", "Lithuania": "Europe",
    # added 2026-09-16: Israel (Haifa Bay industrial vs Tel Aviv control EBC
    # biomonitoring). The archive carried Turkiye, Iran, Kuwait and Iraq into the
    # Middle East & N. Africa group but never Israel, so this record would have been
    # dropped into Global / multi-region and inflated that bar from 9 to 10 on a day
    # when every single-site record is genuinely locatable.
    "Israel": "Middle East & N. Africa",
    "Bosnia and Herzegovina": "Europe",  # 2026-12-04 (3 Dec issue)
    # added 2026-09-18: Hungary (Budapest 7-day ambulatory-EEG sleep panel). The archive
    # carried Poland, Czech Republic, Bulgaria, Albania and Lithuania into Europe but
    # never Hungary; unmapped, the only European record of the issue would have landed
    # in Global / multi-region and left the Europe bar empty.
    "Hungary": "Europe",
    "Serbia": "Europe",  # 2026-10-12 run (9 Oct issue): Belgrade PM10 PMF
    # added 2026-08-24: an ACP kinetic-modelling paper whose "field site" is a pooled
    # set of field and chamber growth-rate datasets across several continents. It is
    # genuinely multi-region rather than unlocatable, so it is named explicitly here
    # instead of arriving in the fallback bucket through GEO_NONGEO.
    # added 2026-09-25: GBD 2021 stroke-attribution re-cut over 39 countries/territories of
    # the Americas. Written without the word "America" on purpose - the ("america","USA")
    # needle would otherwise file a hemispheric GBD analysis as a US study.
    "Western Hemisphere, 39 countries and territories (GBD 2021)": "Global / multi-region",
    "Global / multi-region": "Global / multi-region",
}
# Same closure for geography. On 2026-08-05 only four of the thirteen group names were
# self-mapped; "Sub-Saharan Africa", "Global / multi-region", "Oceania" and six others
# would have collapsed to the unmapped bucket. Generated, not hand-listed.
geo_group.update({"SSA multi-country": "Sub-Saharan Africa", "Malawi": "Sub-Saharan Africa", "Somalia": "Sub-Saharan Africa", "Mongolia": "East Asia (ex-China)",
                  "Asia": "Global / multi-region", "Not stated": "Global / multi-region"})  # 2026-11-10
geo_group.update({v: v for v in set(geo_group.values())})
# Aliases and sub-national place names. `geo` is written as free text on the record
# ("Chiang Mai, Thailand", "Bogota, Colombia", "Ile-Ife, Nigeria"), so an exact-key
# lookup silently dumps everything into the fallback. On 2026-08-03 that put 20 of 25
# records into "Global / multi-region" and made the f3 right panel worthless - the same
# failure class as the design-map fall-through fixed on 01/02 Aug. Resolution is now
# exact -> alias -> substring, and anything still unresolved is PRINTED, so a new
# unmapped place is visible in the run log instead of being absorbed silently.
GEO_ALIAS = {
    "United States": "USA", "US": "USA", "U.S.": "USA",
    "United Kingdom": "UK", "Korea": "South Korea",
}
GEO_SUBSTR = [
    ("arabian peninsula", "Middle East"),  # 2026-10-22
    ("burkina faso", "Burkina Faso"), ("croatia", "Croatia"), ("middle east", "Middle East"),  # 2026-10-02
    ("gambia", "Gambia"), ("macedonia", "North Macedonia"), ("skopje", "North Macedonia"), ("united arab emirates", "United Arab Emirates"), ("abu dhabi", "United Arab Emirates"),  # 2026-10-16
    ("peru", "Peru"),  # 2026-10-16b (no "lima" needle: it matches KaLIMAntan)
    ("sierra leone", "Sierra Leone"),  # 2026-12-01 (26 Nov issue: national mortality time series)
    ("mongolia", "Mongolia"), ("ulaanbaatar", "Mongolia"), ("sub-saharan", "SSA multi-country"),  # 2026-12-04 issue (11 Dec run)
    ("uganda", "Uganda"), ("mozambique", "Mozambique"), ("uk (", "UK"),  # 2026-12-04 (2 Dec issue: Kampala, Mozambique stove lab, "UK (Greater Manchester)")
    ("united states", "USA"), ("u.s.", "USA"), (" usa", "USA"), ("america", "USA"),
    # added 2026-09-20: "Utah, California, Nevada, Idaho, Colorado (USA)" matched no
    # needle because " usa" is anchored on a leading space and the string has "(USA)".
    # Bare US state names are added for the same reason - a multi-state site list is
    # the normal way a US monitoring-network paper states its geography, and until now
    # every one of them has been silently counted as "Global / multi-region".
    ("(usa", "USA"), ("(u.s", "USA"),
    ("utah", "USA"), ("california", "USA"), ("nevada", "USA"), ("idaho", "USA"),
    ("colorado", "USA"), ("illinois", "USA"), ("texas", "USA"), ("new york", "USA"),
    ("united kingdom", "UK"), ("england", "UK"), ("london", "UK"), ("scotland", "UK"),
    # added 2026-08-08: "Birmingham, UK" fell through because no needle matched the
    # bare country abbreviation. Anchor on the separator so "UKraine"-style false
    # positives cannot match.
    (", uk", "UK"), ("birmingham", "UK"), ("wales", "UK"), ("solihull", "UK"),
    ("china", "China"), ("shanghai", "China"), ("beijing", "China"),
    ("south korea", "South Korea"), ("seoul", "South Korea"), ("korea", "South Korea"),
    ("taiwan", "Taiwan"), ("japan", "Japan"),
    ("thailand", "Thailand"), ("chiang mai", "Thailand"), ("vietnam", "Vietnam"),
    ("india", "India"), ("bangladesh", "Bangladesh"),
    ("ivoire", "Cote d'Ivoire"),  # 2026-09-30
    ("nigeria", "Nigeria"), ("ile-ife", "Nigeria"), ("south africa", "South Africa"),
    ("southern africa", "South Africa"), ("kenya", "Kenya"), ("ghana", "Ghana"),
    ("ethiopia", "Ethiopia"), ("addis ababa", "Ethiopia"),
    ("colombia", "Colombia"), ("bogota", "Colombia"), ("brazil", "Brazil"),
    ("mexico", "Mexico"), ("medellin", "Colombia"),
    ("argentina", "Argentina"), ("san juan", "Argentina"),
    ("germany", "Germany"), ("spain", "Spain"), ("cartagena", "Spain"),
    ("france", "France"), ("italy", "Italy"), ("poland", "Poland"),
    ("hungary", "Hungary"), ("budapest", "Hungary"),
    ("saint petersburg", "Russia (European)"), ("moscow", "Russia (European)"),  # 2026-10-21
    ("serbia", "Serbia"), ("belgrade", "Serbia"),  # 2026-10-12
    ("netherlands", "Netherlands"), ("denmark", "Denmark"), ("norway", "Norway"),
    ("greece", "Greece"), ("sweden", "Sweden"), ("stockholm", "Sweden"),
    ("gothenburg", "Sweden"), ("uppsala", "Sweden"), ("europe", "Europe"),
    ("canada", "Canada"), ("iran", "Iran"), ("turkiye", "Turkiye"), ("turkey", "Turkiye"), ("bosnia", "Bosnia and Herzegovina"),
    ("australia", "Australia"),
    ("global", "Global"), ("multi-region", "Global"), ("worldwide", "Global"),
    # surfaced by the unmapped diagnostic when it was first run over 31 Jul - 2 Aug;
    # these matter for the weekly/monthly rollups, not just for today's issue
    ("hong kong", "China"), ("finland", "Norway"), ("northern ireland", "UK"),
    ("ireland", "Europe"), ("bulgaria", "Bulgaria"), ("sofia", "Bulgaria"),
    ("antwerp", "Europe"), ("oslo", "Norway"), ("zagreb", "Europe"),
    ("siberia", "Global"), ("multi-country", "Global"), ("czech", "Czech Republic"),
    ("pakistan", "India"), ("indonesia", "Vietnam"), ("malaysia", "Vietnam"),
    ("singapore", "Vietnam"), ("egypt", "Turkiye"), ("saudi", "Turkiye"),
    # added 2026-08-27 with the Casablanca formaldehyde record. "Turkiye" is the
    # key that carries the Middle East & N. Africa group; Morocco is N. Africa.
    ("morocco", "Turkiye"), ("pakistan", "India"), ("indonesia", "Vietnam"),
    ("reunion", "France"), ("belgium", "Europe"), ("arctic", "Arctic Ocean"),
    ("new zealand", "Australia"), ("switzerland", "Europe"), ("sweden", "Norway"),
    ("belgium", "Europe"), ("austria", "Europe"), ("portugal", "Europe"),
    # added 2026-08-05
    ("philippines", "Philippines"), ("quezon city", "Philippines"), ("manila", "Philippines"),
    ("arctic", "Arctic Ocean"), ("svalbard", "Arctic Ocean"), ("antarctic", "Antarctica"),
    ("benevento", "Italy"), ("salt lake city", "USA"),
    # added 2026-08-11: the geo diagnostic fired for three labels that were all being
    # pooled into "Global / multi-region", which inflated that bar from 7 to 10 and
    # made f3's right panel misreport the corpus. "Idealised terrain" is the geo-side
    # sibling of the GEO_NONGEO chamber/simulation cases and belongs in the fallback
    # by intent; the other two are real places that simply had no needle.
    ("faroe", "Denmark"), ("west africa", "Nigeria"),
    ("idealised", "Global"), ("idealized", "Global"),
    # added 2026-08-22 from the unmapped diagnostic: an airborne-microplastic campaign
    # in Phnom Penh and a post-fire biomonitoring network in Elbasan. Both are real
    # study sites that simply had no needle; without these they inflate the
    # "Global / multi-region" bar, which is the 2026-08-03 failure mode.
    # Named directly in geo_group rather than routed through a neighbouring country's
    # key -- the ("pakistan", "India") style of hop is correct in outcome and
    # misleading to read, as the 2026-08-17 entry notes.
    ("cambodia", "Cambodia"), ("phnom penh", "Cambodia"),
    ("cyprus", "Cyprus"), ("tanzania", "Tanzania"), ("kuwait", "Kuwait"),
    ("albania", "Albania"), ("elbasan", "Albania"),
    ("iraq", "Iraq"), ("mesopotamia", "Iraq"),
    # added 2026-09-22 from the unmapped diagnostic: the MUTOTO household-air-pollution
    # record in Bukavu. A real site with no needle; named directly rather than hopped.
    ("congo", "DR Congo"), ("bukavu", "DR Congo"),
    # added 2026-09-24: Kathmandu Valley and Jordan records; and "USA (Atlanta)" /
    # "USA (older-adult households)" - a LEADING "usa" had no needle (" usa" and "(usa"
    # both need a preceding character). Anchored as "usa (" to avoid matching inside words.
    ("nepal", "Nepal"), ("kathmandu", "Nepal"), ("jordan", "Jordan"), ("usa (", "USA"),
    # added 2026-09-29 (26 Sep backfill): Luanda, Temuco and Karaganda records fell through.
    ("angola", "Angola"), ("luanda", "Angola"), ("chile", "Chile"), ("temuco", "Chile"),
    ("kazakhstan", "Kazakhstan"), ("karaganda", "Kazakhstan"),
    # Greenland: geographically North American (Danish realm); binned with North America 2026-09-29
    ("greenland", "Greenland"),
    # added 2026-08-12: a GBD paper whose study setting is the whole of Asia had no
    # needle. MUST stay last in this list - "asia" is a substring of "malaysia" and of
    # "east asia"/"south asia", all of which have their own earlier needles, so the
    # ordering is what keeps this from swallowing them. A continent-wide GBD setting
    # belongs in the multi-region bucket, not in any single sub-region.
    ("asia", "Global"),
]
# Labels that are honestly not geographic. They belong in the fallback bucket by
# intent, not by accident, so they must not trip the unmapped warning.
GEO_NONGEO = ("chamber", "laboratory", "lab ", "n/a", "not stated", "not applicable",
              "method", "synthetic", "simulation", "in vitro", "in silico", "deposit",
              "computational", "no site", "theoretical", "modelled only",
              # added 2026-09-20: metadata-only records state their geography as
              # "Not recoverable from metadata". That is an absence of information,
              # not a claim of global scope, but it lands in the same fallback bucket
              # as a chamber study either way - routing it through GEO_NONGEO at least
              # stops it tripping the unmapped diagnostic every issue the Crossref leg
              # carries the day. If metadata-only stays above ~20% of a period, the
              # fallback bucket needs splitting; flagged for the monthly.
              "not recoverable",
              # added 2026-09-21: two filter-media records state their setting as
              # "Bench (<application>)" - a bench challenge rig standing in for a
              # barn and for a baghouse. The application is the paper's motivation,
              # not its study site, so this is the same case as "chamber". Safe as a
              # bare substring: it sits AFTER GEO_SUBSTR in geo_of, so a real site
              # that happens to contain the word still resolves to its country first.
              "bench")
_geo_unmapped = set()
def geo_of(g):
    g = (g or "").strip()
    if g in geo_group:
        return geo_group[g]
    if GEO_ALIAS.get(g) in geo_group:
        return geo_group[GEO_ALIAS[g]]
    low = g.lower()
    for needle, key in GEO_SUBSTR:
        if needle in low:
            return geo_group[key]
    # A chamber/methods paper with no field site is genuinely not geographic.
    if any(w in low for w in GEO_NONGEO) or not low:
        return "Global / multi-region"
    _geo_unmapped.add(g)
    return "Global / multi-region"

geo = collections.Counter(geo_of(p["geo"]) for p in PAPERS)
if _geo_unmapped:
    print("!! geo unmapped (add to geo_group/GEO_SUBSTR):", sorted(_geo_unmapped))
if _design_unmapped:
    print("!! design unmapped (add to design_group):", sorted(_design_unmapped))

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=SZ(9.4, 3.9),
                               gridspec_kw={"wspace": 0.46})
pi = sorted(pmc.items(), key=lambda kv: kv[1])
ax1.barh([k for k, _ in pi], [v for _, v in pi],
         color=[TEAL, SKY, SAGE, AMBER, CLAY, VIOLET, DEEP][:len(pi)][::-1],
         height=0.6, zorder=3)
for i, (_, v) in enumerate(pi):
    ax1.text(v + max(pmc.values()) * 0.018, i, str(v), va="center", fontsize=FS(8.4), fontweight="bold")
# Headroom must be PROPORTIONAL, not a flat +1.2. The value label is drawn at
# v + max*0.018, so at rollup scale (max=213 on 2026-08-31) the label for the longest
# bar starts 3.8 units past the axis limit, is clipped outside the axes and lands on
# the right panel's tick labels -- "213" printed over "Global / multi-region".
# Found at proof of the August monthly, 2026-09-01.
ax1.set_xlim(0, max(pmc.values()) * 1.10 + 1.2)
ax1.set_title("Particle metric under study", pad=8)
ax1.set_xlabel("Records")
ax1.xaxis.grid(True, color=GRID, lw=0.7, zorder=0); ax1.set_axisbelow(True)
despine(ax1, keep=("bottom",)); ax1.tick_params(axis="y", length=0, labelsize=FS(8.2))

gi = sorted(geo.items(), key=lambda kv: kv[1])
ax2.barh([k for k, _ in gi], [v for _, v in gi],
         color=[DEEP, TEAL, SKY, SAGE, AMBER, CLAY, CORAL, VIOLET][:len(gi)][::-1],
         height=0.6, zorder=3)
for i, (_, v) in enumerate(gi):
    ax2.text(v + max(geo.values()) * 0.018, i, str(v), va="center", fontsize=FS(8.4), fontweight="bold")
ax2.set_xlim(0, max(geo.values()) * 1.10 + 1.2)   # same fix as ax1, see above
ax2.set_title("Geographic provenance of evidence", pad=8)
ax2.set_xlabel("Records")
ax2.xaxis.grid(True, color=GRID, lw=0.7, zorder=0); ax2.set_axisbelow(True)
despine(ax2, keep=("bottom",)); ax2.tick_params(axis="y", length=0, labelsize=FS(8.2))
save(fig, "f3_metric_geography.png")

# ---------------------------------------------------------------- 4. subtopic x design heatmap
subs = [k for k, _ in counts.most_common()]
dgs  = [k for k, _ in dg.most_common()]
M = np.zeros((len(subs), len(dgs)))
for p in PAPERS:
    M[subs.index(p["sub"]), dgs.index(dgrp(p["design"]))] += 1

from matplotlib.colors import LinearSegmentedColormap
cmap = LinearSegmentedColormap.from_list("pm", [PAPER, "#BFD8DD", SKY, TEAL, DEEP])

fig, ax = plt.subplots(figsize=SZ(7.8, 4.6))
im = ax.imshow(M, cmap=cmap, aspect="auto", vmin=0, vmax=max(3, M.max()))
ax.set_xticks(range(len(dgs))); ax.set_xticklabels(dgs, rotation=32, ha="right", fontsize=FS(7.8))
ax.set_yticks(range(len(subs))); ax.set_yticklabels(subs, fontsize=FS(8.2))
for i in range(len(subs)):
    for j in range(len(dgs)):
        if M[i, j] > 0:
            ax.text(j, i, int(M[i, j]), ha="center", va="center", fontsize=FS(8.6),
                    fontweight="bold", color=PAPER if M[i, j] >= 0.45 * max(3, M.max()) else INK)  # 2026-11-01 contrast fix
ax.set_xticks(np.arange(-.5, len(dgs), 1), minor=True)
ax.set_yticks(np.arange(-.5, len(subs), 1), minor=True)
ax.grid(which="minor", color=PAPER, lw=2.0)
ax.tick_params(which="minor", length=0); ax.tick_params(length=0)
for s in ax.spines.values(): s.set_visible(False)
ax.set_title("Where the work is happening: subtopic x study architecture", pad=10)
cb = fig.colorbar(im, ax=ax, fraction=0.024, pad=0.02)
cb.outline.set_visible(False); cb.ax.tick_params(length=0, labelsize=FS(7.5))
save(fig, "f4_heatmap.png")

# ---------------------------------------------------------------- 5. forest plot
# At 62 pooled estimates a single panel is unreadable however tall it gets, because the
# page caps its height. Split into equal panels of <=32 rows, each rendered on its own
# page by the document. Daily issues (few estimates) still get exactly one panel.
colmap = collections.defaultdict(lambda: SLATE, {"HR": TEAL, "OR": CLAY, "IRR": VIOLET,
          "RR-equiv": SAGE, "RR": SAGE, "beta": SKY, "%": AMBER, "r": DEEP})
def _hasci(e):
    return e.get("lo") is not None and e.get("hi") is not None and e["hi"] > e["lo"]

# DEFECT, found 2026-09-21. This panel was written for ratio measures and only ever
# fed ratio measures, so three ratio assumptions were load-bearing and invisible:
# a log x-axis, a null line hardcoded at 1.0, and a geometric-mean span floor. The
# 21 Sep issue carried the first difference-scale estimates in the watch's history
# (two SD-scale betas, both negative) and `(_glo * _ghi) ** 0.5` returned a COMPLEX
# number, which is why the build died in a comparison rather than at the axis.
# Note colmap has had a "beta" entry since the palette was written - the colour was
# anticipated, the axis was not. Estimates are now partitioned by scale, and each
# scale gets its own panel with its own axis, null and tick rule. A ratio metric
# whose lower bound is <= 0 is treated as difference-scale defensively, because a
# log axis cannot draw it whatever the metric name claims.
# 2026-11-04: PR, aOR, sHR, RRR, GMR, TR and bare "Ratio" were falling to the linear difference panel with null 0.
_RATIO_METRICS = {"HR", "OR", "RR", "RR-equiv", "IRR", "PR", "aOR", "aHR", "aRR", "sHR", "SHR", "MRR", "RRR", "GMR", "TR", "Ratio", "ratio"}
def _scale_of(e):
    if e["metric"] not in _RATIO_METRICS:
        return "diff"
    vals = [e["est"]] + [e[k] for k in ("lo", "hi") if e.get(k) is not None]
    return "ratio" if all(v > 0 for v in vals) else "diff"

_MAXROWS = 32 if (_S and _E) else 999
_CHUNKS, _AXES = [], []
for _sc in ("ratio", "diff"):                    # ratio first: the historical panel
    _grp = sorted([e for e in EFFECTS if _scale_of(e) == _sc], key=lambda d: d["est"])
    if not _grp:
        continue
    _null = 1.0 if _sc == "ratio" else 0.0
    _lo = min([e["lo"] for e in _grp if e.get("lo") is not None] + [e["est"] for e in _grp] + [_null])
    _hi = max([e["hi"] for e in _grp if e.get("hi") is not None] + [e["est"] for e in _grp] + [_null])
    # DEFECT, found 2026-08-21. The axis auto-scaled to the data, so an issue whose only
    # estimate was RR 1.011 (1.010-1.013) produced a panel spanning 1.5% in which the point
    # sat two-thirds of the way from the null line to the right edge. Nothing about the
    # figure was false and everything about it read as a large effect. Enforce a minimum
    # span of 1.6x in log space (roughly 0.79-1.27 around the null) so that a near-null
    # estimate is *drawn* near the null. Issues with genuinely wide estimates are unaffected.
    # The difference-scale arm enforces the same principle additively: the axis must reach
    # at least 1.6x the largest absolute effect on both sides of zero, so a large negative
    # beta cannot be drawn hard against the panel edge and a small one cannot be inflated.
    if _sc == "ratio":
        _MINSPAN = 1.6
        if _hi / _lo < _MINSPAN:
            _mid, _half = (_lo * _hi) ** 0.5, _MINSPAN ** 0.5
            _lo, _hi = min(_lo, _mid / _half), max(_hi, _mid * _half)
    else:
        _reach = 1.6 * max([abs(v) for e in _grp
                            for v in ([e["est"]] + [e[k] for k in ("lo", "hi")
                                                    if e.get(k) is not None])] or [1.0])
        _lo, _hi = min(_lo, -_reach), max(_hi, _reach)
    for i in range(0, len(_grp), _MAXROWS):
        _CHUNKS.append(_grp[i:i + _MAXROWS]); _AXES.append((_sc, _null, _lo, _hi))
if not _CHUNKS:
    _CHUNKS, _AXES = [[]], [("ratio", 1.0, 1.0, 1.0)]

for _ci, E in enumerate(_CHUNKS):
    if not E:
        continue
    _sc, _null, _glo, _ghi = _AXES[_ci]
    _fs = (8.6 if (_S and _E) else (7.4 if len(E) <= 20 else 6.6))
    # Row pitch has to beat the label height AFTER the page scales the panel to
    # \linewidth. 0.30in/row rendered at ~11pt of page space for an 8.6pt two-line
    # label; 0.55 gives ~17pt and is legible.
    # The 4.6in floor exists to leave room for the legend; on a one- or two-row issue it
    # leaves the panel 80% empty instead (2026-08-21). Lower the floor for tiny panels.
    # DEFECT, found 2026-09-19. The daily pitch of 0.30in/row was tuned when a daily
    # issue carried 5-7 estimates; at 12 it produced two-line y-labels touching their
    # neighbours. The rollup path already uses 0.55 because it is also wider (10.2in),
    # so the binding quantity is pitch AFTER the panel is scaled to \linewidth. Raise
    # the daily pitch once the row count passes 8. Small issues keep 0.30 and are
    # unaffected, so this cannot reintroduce the 2026-08-21 "80% empty panel" defect.
    _pitch = 0.55 if (_S and _E) else (0.30 if len(E) <= 8 else 0.44)
    _fh = max(3.1 if len(E) <= 2 else 4.6, _pitch * len(E) + 1.9)
    fig, ax = plt.subplots(figsize=((10.2 if (_S and _E) else 8.0), _fh))
    y = np.arange(len(E))
    for i, e in enumerate(E):
        c = colmap[e["metric"]]
        if _hasci(e):
            ax.plot([e["lo"], e["hi"]], [i, i], color=c, lw=2.2, solid_capstyle="round", zorder=3)
            ax.plot([e["lo"], e["lo"]], [i - .16, i + .16], color=c, lw=1.5, zorder=3)
            ax.plot([e["hi"], e["hi"]], [i - .16, i + .16], color=c, lw=1.5, zorder=3)
        ax.scatter([e["est"]], [i], s=52, color=c, zorder=4, edgecolor=PAPER, linewidth=1.0)
        _lbl = (f"{e['est']:.4g} ({e['lo']:.4g}-{e['hi']:.4g})" if _hasci(e)
                else f"{e['est']:.4g} (no CI reported)")
        ax.text(1.025, i, _lbl, transform=ax.get_yaxis_transform(which="grid"),
                fontsize=_fs, va="center", ha="left", color=SLATE, family="monospace")
    ax.axvline(_null, color=CORAL, lw=1.1, ls="--", zorder=2)
    if _sc == "ratio":
        ax.set_xscale("log")
        _pad = (_ghi / _glo) ** 0.10
        ax.set_xlim(_glo / _pad, _ghi * _pad)
        _cand = [0.5, 0.8, 0.9, 1.0, 1.1, 1.25, 1.5, 2, 3, 5, 9]
        _tk = [t for t in _cand if _glo / _pad <= t <= _ghi * _pad]
        # Thin the near-null ticks when the axis spans a wide ratio. 2026-09-13: an issue
        # whose widest interval ran to 15.79 kept 0.8/0.9/1/1.1/1.25/1.5 inside the first
        # eighth of the axis and the labels overprinted into "1 1.11.2". Keep 1.0 (the null
        # line) unconditionally, then require every other tick to sit at least 6% of the
        # axis log-range from the last one kept. Narrow axes are unaffected because the
        # dense candidates are then genuinely far apart in log space.
        _span = math.log10((_ghi * _pad) / (_glo / _pad)) or 1.0
        _keep, _last = [], None
        for t in _tk:
            if t == 1.0 or _last is None or (math.log10(t) - math.log10(_last)) / _span >= 0.06:
                _keep.append(t); _last = t
        _tk = _keep
        ax.set_xticks(_tk); ax.set_xticklabels([("%g" % t) for t in _tk])
        ax.get_xaxis().set_minor_formatter(plt.NullFormatter())
    else:
        # Difference scale: linear axis, null at zero, symmetric so the sign of an
        # effect is read off which side of the dashed line the point falls, not off
        # the number. Ticks are chosen on a 1/2/2.5/5 decade ladder rather than the
        # fixed ratio candidates, which are meaningless here.
        _pad = 0.10 * (_ghi - _glo)
        _x0, _x1 = _glo - _pad, _ghi + _pad
        ax.set_xlim(_x0, _x1)
        _raw = (_x1 - _x0) / 6.0
        _dec = 10 ** math.floor(math.log10(_raw)) if _raw > 0 else 1.0
        _step = next((m * _dec for m in (1, 2, 2.5, 5, 10) if m * _dec >= _raw), 10 * _dec)
        _t, _tk = math.ceil(_x0 / _step) * _step, []
        while _t <= _x1 + 1e-9:
            _tk.append(round(_t, 10)); _t += _step
        if _null not in _tk:
            _tk = sorted(_tk + [_null])
        ax.set_xticks(_tk)
        ax.set_xticklabels([("%g" % t) for t in _tk])
    ax.set_yticks(y)
    def _clip(x, n):
        # DEFECT, found 2026-09-20: `label` is a two-line string and the budget was
        # applied to the whole thing, newline included, so a long first line ate the
        # second line's budget and the clip landed mid-metric -- three rows all read
        # "per 1 SD PM..." and PM2.5 could not be told from PM10 in the label. Clip
        # each line against the budget separately; the exposure line below disambiguated
        # this issue by luck, not by design.
        parts = str(x).split("\n")
        return "\n".join(p if len(p) <= n else p[:n - 1].rstrip(" ,;-") + "\u2026"
                         for p in parts)
    # Long y-labels blow up the figure width under bbox_inches="tight", which then forces
    # the whole panel to be scaled down to \linewidth and undoes the extra height.
    ax.set_yticklabels([f"{_clip(e['label'], 46)}\n{_clip(e['exposure'], 26)}  |  "
                        f"{_clip(e['src'].split(' (')[0], 24)}" for e in E], fontsize=_fs)
    ax.set_xlabel("Effect estimate (%s); dashed line = null (%g)"
                  % ("log scale, ratio measures" if _sc == "ratio"
                     else "linear scale, difference measures", _null))
    ax.set_ylim(-0.7, len(E) - 0.3)
    _ttl = "Quantitative associations reported in %s corpus" % ("the period's" if (_S and _E) else "today's")
    if len(_CHUNKS) > 1:
        _ttl += "  (%d of %d)" % (_ci + 1, len(_CHUNKS))
    ax.set_title(_ttl, pad=10)
    ax.xaxis.grid(True, color=GRID, lw=0.7, zorder=0); ax.set_axisbelow(True)
    despine(ax, keep=("bottom",)); ax.tick_params(axis="y", length=0)
    _used = [m for m in dict.fromkeys(e["metric"] for e in E)]
    handles = [plt.Line2D([], [], color=colmap[m], lw=2.4, label=m) for m in _used]
    ax.legend(handles=handles, loc="lower right", fontsize=_fs, ncol=max(1, len(handles)),
              bbox_to_anchor=(1.0, -0.22 * (4.6 / _fh)))
    save(fig, "f5_forest.png" if _ci == 0 else "f5_forest_%d.png" % (_ci + 1))

# ---------------------------------------------------------------- 6. life-course window strip
stages = ["Preconception /\nin utero", "Infancy &\nearly childhood", "Puberty &\nadolescence",
          "Working-age\nadulthood", "Older adults\n(65+)"]
# 2026-08-11 DEFECT FIX. These five numbers and their annotations used to be a
# SILENT default: if the issue's corpus JSON carried no LIFECOURSE key, f6 rendered
# [5, 3, 2, 3, 4] with exemplars ("firefighter biomarkers", "care-home filtration",
# "PAH endocrine axis") drawn from issues weeks earlier, and nothing in the build
# said so. Today's corpus has none of those records, so the figure would have
# shipped counts describing no paper in the issue -- fabrication, caught only by
# reading the rendered PNG against the store. corpus.save() now writes LIFECOURSE,
# and a missing key is a hard failure rather than a plausible-looking placeholder.
if not LIFECOURSE:
    raise SystemExit(
        "f6: LIFECOURSE missing for this issue. Write it via corpus.save(..., "
        "lifecourse=[...]) -- refusing to render placeholder life-course counts.")
# 2026-11-06: zip() below silently truncated a 4-entry list (4 Nov issue), shifting every
# note one stage left. LIFECOURSE is positional over the five stages; enforce it.
if len(LIFECOURSE) != len(stages):
    raise SystemExit("f6: LIFECOURSE has %d entries, need %d (one per stage, n=0 allowed)" % (len(LIFECOURSE), len(stages)))
stage_hits = [d["n"] for d in LIFECOURSE]
# Re-wrap every note line to the column width. A daily issue writes notes already broken
# to fit, but a rollup POOLS the notes of every issue in the range, and those pooled lines
# routinely run 60-90 characters -- at five columns across 8.4in they then overprint their
# neighbours. Caught on the W37 weekly (2026-09-12), where the infancy, adolescence and
# working-age notes collided into unreadable overlap. Re-wrapping is a correctness fix, not
# a redesign: the same text, held inside its own column.
_LC_COLS = 18 if BIG else 24
def _wrap_note(note):
    out = []
    for line in (note or "").split("\n"):
        out.extend(textwrap.wrap(line, _LC_COLS) or [""])
    return "\n".join(out)
stage_note = [_wrap_note(d["note"]) for d in LIFECOURSE]
fig, ax = plt.subplots(figsize=SZ(8.4, 2.75))
xs = np.arange(len(stages))
ax.plot(xs, [0] * len(xs), color=GRID, lw=3, zorder=1, solid_capstyle="round")
for i, (s, n, note) in enumerate(zip(stages, stage_hits, stage_note)):
    c = SEQ[i]
    ax.scatter([i], [0], s=120 + 95 * n, color=c, zorder=3,
               edgecolor=PAPER, linewidth=2.0, alpha=0.92)
    ax.text(i, 0, str(n), ha="center", va="center", color=PAPER,
            fontsize=FS(10), fontweight="bold", zorder=4)
    ax.text(i, 0.62, s, ha="center", va="bottom", fontsize=FS(8.4), fontweight="bold", color=INK)
    ax.text(i, -0.62, note, ha="center", va="top", fontsize=FS(7.2), color=SLATE)
ax.set_xlim(-0.55, len(stages) - 0.45); ax.set_ylim(-1.5, 1.35)
ax.axis("off")
ax.set_title("Life-course windows addressed %s (records may span several stages)" % PERIODWORD,
             pad=6, fontsize=FS(10))
save(fig, "f6_lifecourse.png")

print("figures:", sorted(os.listdir(OUT)))
print("n_papers:", len(PAPERS))
print("subtopics:", dict(counts))
print("designs:", dict(dg))
print("geo:", dict(geo))
print("pm:", dict(pmc))

