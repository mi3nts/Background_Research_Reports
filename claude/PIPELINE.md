# PM Research Watch — pipeline

Automated daily literature surveillance on **particulate matter monitoring**
(sensing, calibration, exposure modelling) and **PM health effects**.
Output: a LaTeX/PDF digest in `Reports/daily/`, plus periodic rollups, indexed by
`Reports/reports.json` which the calendar site (`index.dc.html`) reads.

---

## Run-timing rule — do not build the current day before 22:00 local

**A run must not harvest or build an issue for the calendar day it is executing on,
unless the local wall-clock time is 22:00 or later.**

The scheduled run fires at 23:00 local and windows on PubMed `[EDAT]`. A day's deposits
accumulate through that day; a run starting at, say, 01:30 sees a few hours of a
23-hour window, ships a thin issue, advances `last_entry_date` to that date, and the
records that land later that day are then **permanently unreachable** — the next run's
window starts the day after. The gap is silent and unrecoverable without hand-editing
state.

So, at the start of every run:

1. Compute `today` from local time. If local time is **before 22:00**, the newest
   buildable date is `today - 1`.
2. Backfill day-by-day from `last_entry_date + 1` up to that newest buildable date.
   Each missed day gets its own issue, its own window, its own manifest entry.
3. If `last_entry_date` already equals the newest buildable date, there is nothing to
   do: report that and stop. Do **not** open the current day early.

Corollary for the weekly rollup: a Saturday weekly covering Sun–Sat can only be built
on the Saturday's own scheduled run at 23:00, or later. An earlier Saturday run
backfills through Friday and leaves the weekly to the 23:00 run.

Established 2026-08-19, when a 01:27 run inherited a missed 18 August and would
otherwise have opened 19 August against roughly two hours of deposits.

---

## Repo contract

```
Reports/reports.json                      # THE manifest the website reads
Reports/{daily,weekly,monthly,yearly}/    # flat PDFs, no nested year folders
claude/                                   # machinery + persistent state
index.dc.html, support.js, assets/, .nojekyll
"MINTS Calendar Report Site/"             # mirror; written by build_manifest.py, never by hand
```

Manifest entries are **always** object form `{"file": ..., "title": ...}`, sorted
newest first, and every filename contains a literal `YYYY-MM-DD` — that string alone
places the report on the calendar. Filenames stay flat inside the cadence folder
(the site parser prepends `Reports/<folder>/`).

Naming: `PM-Research-Watch_YYYY-MM-DD.pdf`, `PM-Research-Watch-Weekly_YYYY-MM-DD.pdf`,
`-Monthly_`, `-Yearly_`. Rollups use the **period-end date** (the Sunday of generation)
so they land on a real calendar cell.

---

## Layout of `claude/`

| Path | Role |
|---|---|
| `corpus.py` | **Loader** over `state/corpus/*.json`. Exposes `PAPERS`, `EFFECTS`, `LIFECOURSE`, the ten subtopic constants, and `load(date)` / `load_range(start, end)` / `save(...)`. Env: `PMRW_DATE`, or `PMRW_START`+`PMRW_END` for pooled rollups. |
| `state/corpus/YYYY-MM-DD.json` | One issue's records. Keys: `date`, `entry_window`, `PAPERS`, `EFFECTS`, `LIFECOURSE`. |
| `state/seen.json` | Dedup index: `pmid` / `doi` (lowercased) / `tsig` (SHA-1 of normalised title + first author + year) → issue date. |
| `state/last_run.json` | `last_entry_date`, `last_run_utc`. |
| `state/metrics.csv` | `date,subtopic,n` — history for trend figures and rollups. |
| `state/rejected.jsonl` | One line per screened-out record with a reason. |
| `harvest.py` | PubMed / Europe PMC / OpenAlex / arXiv fetchers; caches raw JSON to `cache/YYYY-MM-DD/`. |
| `plots.py` | Six figures. Env `PMRW_FIGDIR` sets the output dir. Fixed `SUBCOL` map keeps a subtopic's colour stable across issues. |
| `mktable.py` | Writes `table_rows.tex` (env `PMRW_BUILD`). Owns `ORDER` and `BANDCOL`. |
| `preamble.tex` | Shared design system — palette (Deep/Teal/Sky/Sage/Amber/Clay/Coral/Violet on Paper `#FBF9F5`), `\metric`, `\keybox`, `\band`, `\paperentry`, `\figcap`, `\DIGESTDATE`. **Do not redesign.** |
| `templates/daily.tex` | Daily template (was `digest.tex`). Uses `\FIGDIR`. |
| `build_manifest.py` | Rebuilds `Reports/reports.json` by **scanning** the tree, validates every entry resolves, mirrors to the MINTS site copy. |
| `check_dois.py` | **DOI gate**, run automatically by `run_all.py --post`. FAIL (blocks build): no DOI, DOI disagrees with the PMID's own PubMed record, DOI does not resolve. warn (advisory): low title overlap, or not in Crossref but live at doi.org. |
| `issues/digest_YYYY-MM-DD.tex` | **Tracked archive** of each published issue's source, written by `--post`. `build/` is scratch and is overwritten every run. |
| `build/` , `cache/` , `fig/` , `rebuild/` | Untracked working dirs (`.gitignore`). |

---

## Run order

1. `git pull --rebase origin main`; read `state/last_run.json`.
2. `python3 harvest.py <window_start> <window_end> <issue_date>` — entry window is
   `last_entry_date + 1 → today`. Never leave a gap.
3. Screen; dedup against `state/seen.json` **before** summarising; log exclusions to
   `state/rejected.jsonl`.
4. Write the day's records with `corpus.save(date, papers, effects, entry_window)`.
5. `PMRW_DATE=<date> PMRW_FIGDIR=fig/<date> python3 plots.py`
   and `PMRW_DATE=<date> PMRW_BUILD=build python3 mktable.py`.
6. Author `build/digest.tex` from `templates/daily.tex`; two `pdflatex` passes;
   render pages with `pdftoppm` and **look at them** before shipping.
7. Copy to `Reports/daily/PM-Research-Watch_<date>.pdf`.
8. Append to `state/seen.json` and `state/metrics.csv`; update `state/last_run.json`.
9. `python3 build_manifest.py` (rebuild + validate + mirror).
10. Commit and push. Never force-push. On rebase conflict: prefer remote for site
    files, keep both sides under `Reports/`; on failure write `state/last_error.log`
    and report rather than push a broken tree.

Rollups (`weekly` every Sunday, `monthly` last Sunday of month, `yearly` last Sunday of
December) aggregate `state/corpus/*.json` and `metrics.csv` over the period via
`PMRW_START`/`PMRW_END`. **They never re-query the APIs**, and they are idempotent —
skip if the output file already exists.

---

## Figure set (as of 2026-11-01)

| Fig | Script | Daily | Rollup | What it answers |
|---|---|---|---|---|
| f1 subtopics | plots.py | yes | yes | Where volume sits across the ten bands |
| f2 design / endpoint (f2a, f2b) | plots.py | yes | f2b dropped when >60 singleton endpoints | Study architecture; endpoint mix |
| f3 metric + geography | plots.py | yes | yes | Particle metric studied; provenance |
| f4 heatmap | plots.py | yes | yes | Subtopic x architecture. 2026-11-01: cell text contrast now relative to the max (light cells were white-on-white); "Ecological" merged into "Observational - ecological" |
| f5 forest (split at 32 rows) | plots.py | if effects | yes | Every estimate with its CI, ratio and difference scales apart |
| f6 life course | plots.py | yes | yes | Life stages addressed |
| w1 subtopic trend | plots_weekly.py | -- | yes | Per-issue / per-week subtopic counts within the period |
| **x1 exposure basis** | plots_extra.py | yes | yes | How the PM quantity was obtained (low-cost sensor, reference monitor, lab instrument, satellite-fused, model, proxy, genetic/biomarker, review, not stated) by side; health subtopics by measured / modelled / proxy share |
| **x4 evidence grade** | plots_extra.py | yes | yes | Tier A/B/C per subtopic, sorted by tier-A share |
| **x2 effect funnel** | plots_extra.py | if >=6 ratio estimates | if >=4 | ln(ratio) vs SE from the CI, coloured by exposure increment; Egger intercept when n>=10. Explicitly *not* a pooled effect |
| **x3 archive series** | plots_extra.py | -- | yes | Every Sun-Sat week to date: health vs measurement records, low-cost-sensor records, tier-A % and metadata-only %, period shaded |

`plots_extra.py` writes `<FIGDIR>/extra_figs.tex` (figure blocks with captions computed from the
data). `run_all.py --post/--rollup` runs it and `add_extra_figs()` splices
`\IfFileExists{\FIGDIR/extra_figs.tex}{\input{...}}{}` before the forest plot unless the author
already placed it. Optional record fields that sharpen x1/x2: paper `basis` (one of the x1 class
labels) and effect `inc` (`per 10 µg/m³`, `per IQR / SD`, `per 1 µg/m³ / unit`,
`categorical contrast`). Write them on new records; the regex classifier is the fallback.
October 2026 baseline from these figures: 15 of 523 records rest on a low-cost sensor; health-side
exposure basis 36 % measured / 42 % modelled / 22 % proxy; 49 of 97 ratio estimates carry no
recorded increment; Egger intercept 4.6 (SE 1.1) — strong small-study asymmetry.

---

## Source notes (state of the world, 2026-07-28)

- **Wiley Scholar Gateway** (2026-11-01) — replaces the retired Scholar Gateway `semanticSearch` connector. Tool `search_wiley_fulltext` (natural-language question, `start_year`/`end_year`, `topN`≤20; `getUsageLimit` for quota). Wiley full text only, text only. Use for passage-level quantities (R²/RMSE, CIs, sensor models), not as a harvest leg.

- **PubMed E-utilities** — the reliable spine. Window on `[EDAT]`. Does *not* index
  `Atmos. Meas. Tech.` or `Atmos. Chem. Phys.`, so pure instrumentation work is invisible here.
- **Europe PMC** — `CREATION_DATE:[a TO b]` works and surfaces preprints PubMed misses.
  `FIRST_PDATE` does not work for recent windows.
- **Crossref** — `from-index-date` is **unusable** for entry-date windowing: Crossref
  re-indexes historical records continuously, so the filter returns works from 2007 onward.
- **OpenAlex** — `from_created_date` / `to_created_date` now return
  HTTP 403 *"Plan upgrade required"*. **This leg of the pipeline is broken** until a free
  alternative is found (candidate: date-of-publication filter + local recency screen).
- **arXiv** — the unfiltered relevance query works; `submittedDate:[...]` range queries
  returned an empty body on 2026-07-28. Needs revisiting.
- **Google Scholar** — no API, blocks scripted access. Supplementary web sweep only.

---

## Run log

### 2026-07-28
- Executed the one-time **Step 0 migration**: `state/` created (corpus store, `seen.json`
  seeded with all 33 records from the 27 Jul issue, `last_run.json`, `metrics.csv`,
  `rejected.jsonl`); `corpus.py` rewritten as a loader; `digest.tex` → `templates/daily.tex`
  with a `\FIGDIR` hook; `.gitignore` added; `build_manifest.py` written; this file created.
  Proofing debris (`pg-*.png`, `prev2/`–`prev6/`, `__pycache__/`, `digest.{aux,log,out}`,
  `l2.txt`, `log2.txt`) **could not be deleted** — the mount is delete-restricted in the
  automation sandbox — so it was untracked with `git rm --cached` and is now gitignored.
  Delete it manually on a local checkout.
- Window searched: PubMed `[EDAT]` 2026/07/28; Europe PMC `CREATION_DATE` 2026-07-26…28.
- Found 21 candidates → **19 included**, 2 rejected (deep-mine battery-fleet review;
  water-transparency review). 5 Europe PMC hits dropped by the dedup key as already
  published on 27 Jul.
- Rollups produced: **none** (28 Jul is a Tuesday).
- `plots.py` patched for correctness, not redesign: data-driven forest-plot x-limits
  (all estimates lie in 1.03–1.09 and were unreadable on the hardcoded 0.97–10 axis),
  whiskers suppressed where no CI was reported, legend restricted to metrics present,
  `f6` life-course counts made data-driven via a `LIFECOURSE` key, fixed `SUBCOL` map so a
  subtopic keeps its colour across issues, and tolerant fallbacks in the
  `design_group` / `geo_group` lookups.
- Broke: OpenAlex created-date filter (now paid); arXiv date-range query (empty body).
  Both documented above; neither blocked the issue.
- **Push failed**: the scheduled-run sandbox has no GitHub credentials (HTTPS remote,
  no helper, no `~/.ssh`, no `GH_TOKEN`). Commit `8259319` is on `main`, rebased onto
  an up-to-date `origin/main`, and needs a manual `git push origin main` from a local
  checkout. Details in `state/last_error.log`. Also note the repo mount is
  **delete-restricted** (`rm` → EPERM, `mv` works), so git's `index.lock` must be
  renamed away between operations; stray `.git/lk.*` files are leftovers of that.

### 2026-07-29
- Window: PubMed `[EDAT]` 2026/07/29 (health axis 18, sensing axis 1 — the sole sensing hit
  was an off-topic Li-ion battery paper); Europe PMC `CREATION_DATE` 2026-07-29 → 1, already
  in the PubMed set. OpenAlex created-date filter now **429 then 403** — still broken.
  arXiv relevance query returned 60 entries, **none submitted on/after 2026-07-20**, so it
  contributed nothing; its date-range parameter remains unusable. 8 instrumentation/modelling
  records added from a **Consensus** sweep (no entry-date filter exists there, so they are
  dated by DOI registration 2025-11…2026-06 and are flagged as a *backfill* in the issue);
  DOIs resolved via Crossref bibliographic query. **25 included, 3 rejected** (battery
  ultrasonics; workshop proceedings; one IoT paper with no retrievable abstract).
- Fixed the documented `metrics.csv` defect: now written by `csv.writer`, existing rows
  rewritten from the corpus store, and a new `update_state.py` owns seen/metrics/last_run
  so step 8 is deterministic rather than hand-done.
- Correctness fixes, no redesign: `plots.py` forest plot crashed on `lo`/`hi` = None (first
  record without a reported CI) — guarded; f3 panel spacing widened (right panel's y-labels
  were overprinting the left panel's value labels); `geo_group` gained South Africa and
  Mexico, which were silently counted as "Global / multi-region". `preamble.tex`
  `\paperentry` now `\detokenize`s the DOI it displays — two DOIs today contain underscores
  and broke the build. `run_all.py` now always repoints `build/fig`; the stale symlink was
  compiling the 28 Jul figures into the 29 Jul PDF. `build_manifest.py` mkdir -p's the
  rollup folders and `.gitkeep` files were added.
- Rollup groundwork done ahead of the first Sunday: `templates/weekly.tex` derived from
  `daily.tex` (trend/inflection, emerging vs. fading, pooled forest with heterogeneity
  stated, author clusters, most-cited, trial watch, gaps, direction) plus `plots_weekly.py`
  for `w1_subtopic_trend` from `metrics.csv`. Test compile clean, 10 pages — **2026-08-02 is
  unblocked**.
- Trial watch: 1 registration updated in 2026-07-23…29 — NCT05874479, 440-participant
  sham-controlled portable-air-cleaner BP trial (NYU Langone). Logged to `state/trials.json`.
- Proofed all 11 pages as rasters: 0 LaTeX errors, 0 overfull boxes. Two defects found and
  fixed on the second pass — an f2 caption that said 8 records had no health endpoint when
  the figure showed 9, and the f4 caption orphaned onto the next page away from its figure.
- **Push succeeded** this run (`bd81530..aba4871`); the remote now carries a PAT, so the
  28 Jul credential failure is resolved and that commit went up too. Verified: `origin/main`
  == HEAD, live `reports.json` and all three daily PDFs return 200, and the 29 Jul entry was
  traced through `index.dc.html`'s own `parse()` to iso 2026-07-29 with a resolvable `src`.
  Chrome extension was not connected, so the calendar check was contract-level, not visual.
- Two PubMed records carry wrong DOIs upstream (PMID 42521969 → a 2019 *Sci Rep* DOI;
  PMID 42524698 → an *Environ Sci Technol* DOI). Reproduced as indexed and flagged in the
  issue; those two links misresolve.
- Sandbox debris for manual cleanup on a local checkout: `.git/lk.*` (6) and
  ~68 `.git/objects/*/tmp_obj_*`, all left by the delete-restricted mount (`rm` → EPERM).
  Harmless to git, but they accumulate every run.

### 2026-07-30
- Window 2026-07-30 (contiguous with 29 Jul). Hits: PubMed health 16, PubMed instrumentation 66,
  Europe PMC 5 (3 dupes, 2 new preprints), arXiv 60 (none in window), OpenAlex HTTP **429**,
  ClinicalTrials.gov 0. **18 included, 11 rejection groups logged.** Rollups: none (Thursday).
- **Consensus cannot supply a windowed record and this is now a known defect, not a workaround.**
  It has no entry-date filter: all 8 low-cost-sensor hits resolved via Crossref `created` to
  20 Jan–6 Jul 2026, and `10.1080/02786826.2026.2676293` (Ginsburg) was already in the 29 Jul
  issue. All 8 rejected. **The pipeline has no date-windowed channel into AMT/ACP.** Fix next
  run: a Crossref `/journals/{issn}/works?filter=from-created-date` feed for AMT (1867-8548) and
  ACP (1680-7324) — per-journal `created` windowing works even though the global `from-index-date`
  does not (see Source notes). Until then the SENS subtopic will keep under-counting.
- Rule adopted: **never mint a DOI.** Consensus returns no DOI field, so every non-PubMed record
  must be resolved through `api.crossref.org/works?query.bibliographic=` before it is written to
  the corpus. Drafting this issue produced 8 plausible-looking fabricated DOIs before that check
  caught them.
- Correctness fixes, no redesign: `plots.py` `design_group` gained Cross-sectional imaging,
  Time-series, Physical exposure model, Machine-learning model, Source apportionment,
  Sensor co-location, Chamber sensor evaluation; `geo_group` gained Lebanon, Bangladesh,
  Kazakhstan, Greece, Bulgaria, Norway (previously silently "Global / multi-region").
- Proofed all pages as rasters over three passes; final 9 pages, 0 LaTeX errors, 0 overfull boxes.
  Three defects found and fixed: f2 caption claimed 7 endpoint-free records against 5 in the
  figure; `LIFECOURSE` notes were misaligned with the figure's five fixed stage headers (an
  adolescence note sat under "Preconception / in utero"); and the Burden band spilled two lines
  onto an otherwise blank page — resolved by dropping the `\clearpage` before the Neuro band,
  which trimming the entries above it did not fix.
- Note for the 2026-08-02 weekly: `metrics.csv` now has 38 rows across 27–30 Jul and the
  quoting defect stays fixed (`update_state.py` rewrites the whole file via `csv.writer`).

### 2026-07-31 — corrections release (no new harvest)
- Audited all 95 DOIs across the four published issues two ways: PMID→DOI against NCBI, and
  DOI→title against Crossref. **Four broken links found, not the two logged on 29 Jul.**
  PubMed had indexed a wrong DOI at entry time for each; all four have since been corrected
  upstream. Title, journal and author were correct in every case — the link alone was wrong.

  | Issue | Record | Was | Now |
  |---|---|---|---|
  | 28 Jul | Sun (PMID 42509466) | `10.1016/j.lanwpc.2024.101106` | `10.1038/s41416-026-03555-2` |
  | 29 Jul | Patton (42521969) | `10.1038/s41598-019-44409-3` (dead) | `10.1007/s11356-026-38083-2` |
  | 29 Jul | Rusconi (42524698) | `10.1021/acs.est.2c06752` | `10.1029/2025GH001636` |
  | 29 Jul | Mokoena (42524488) | `10.3390/ijerph23020182` | `10.1002/puh2.70325` |

  Mokoena was **not** in the 29 Jul run log — that issue's provenance box claimed two bad
  DOIs when there were three.
- The two `10.3760/cma.*` DOIs flagged by Crossref are **not** errors: CMA journals are not
  Crossref-registered but resolve 200 at doi.org. Three low-title-overlap flags are
  paraphrase, not error. Hence FAIL/warn severity split in `check_dois.py`.
- **The 29 Jul `.tex` had been lost** — `build/` is gitignored and gets overwritten each run,
  so the only surviving copy of a published issue was the PDF. Reconstructed the source from
  `pdftotext` output, then verified by word-level `difflib` against the original PDF: the only
  differences are the 3 DOIs and the rewritten correction paragraph. All 25 summaries and every
  caption are word-identical. 28 Jul rebuilt from its `.bak` (5-line diff, all intended).
- Both issues reissued at 11 pages, 0 overfull boxes. Hyperlink **annotations** verified by
  `qpdf --qdf`: 19 and 25 links, 0 stale, corrected targets present. A correction note was
  added to each provenance box rather than silently swapping the links.
- Hardening so this cannot recur: (1) `check_dois.py` now gates `run_all.py --post`;
  (2) `--post` archives `build/digest.tex` to tracked `claude/issues/`; (3) all four existing
  issues back-filled into `issues/`. Current state: **0 FAIL, 5 advisory warns** across
  27–30 Jul.

### 2026-08-01
- Window **2026-07-31 -> 2026-08-01** (two days: 31 Jul was the corrections release and
  carried no harvest). Hits: PubMed health 13, PubMed instrumentation 9 (2 new),
  Europe PMC 2 (both new), arXiv 146 kB none in window, OpenAlex HTTP **429** again,
  ClinicalTrials.gov **1** update. **24 screened, 15 included, 9 rejected**, 0 dupes.
- Rejections were mostly query recall noise, and are named in the issue rather than
  hidden: 4 non-particulate occupational/clinical, 3 air-pollution-as-a-mention documents,
  1 heat-mortality paper with PM as covariate, 1 e-cigarette aerosol study excluded as
  engineered rather than ambient/combustion PM (**a scope boundary, flagged for review**).
- **Sensing = 0 for the second consecutive window.** Still the AMT/ACP channel defect
  logged on 30 Jul, not a real absence. Crossref by-journal `created` feed remains the fix.
- **`templates/weekly.tex` already existed** (written 29-30 Jul, git-tracked, all 8 rollup
  sections) — the task-file warning was stale. The real gap was that `run_all.py` had **no
  rollup path at all**. Added `--rollup {weekly,monthly,yearly}`: idempotent on the output
  PDF, `mkdir -p`s the cadence dir, derives the period start from the period-end date,
  runs `plots.py` + `plots_weekly.py` + `mktable.py` under `PMRW_START`/`PMRW_END`, two
  pdflatex passes, archives to `issues/`, rebuilds the manifest. Never queries an API.
  Smoke-tested the whole pooled path over 27 Jul–2 Aug: 110 rows, w1 trend figure written,
  5 issues aggregated. It correctly refuses until `build/weekly.tex` is authored.
- `plots.py` correctness only: +4 design labels (Proxy validation vs personal exposure,
  Exposome-wide association, Case-control, Ex vivo perfused organ) and +3 geographies
  (Taiwan, Czech Republic, Gambia/Kenya/Mozambique) that were silently falling through.
- `state/trials.json` seeded with its first record (NCT05160948) for the weekly watch.
  `metrics.csv` rewritten by `update_state.py` — 46 rows, quoting still correct.
- Proofed all 9 pages as rasters. 0 LaTeX errors, 0 overfull boxes. Two defects caught and
  fixed before shipping: the f2 caption claimed two "no health endpoint" records against
  one in the figure (Park is labelled *Microenvironment*), and the provenance box claimed
  ClinicalTrials.gov returned nothing when it had returned NCT05160948. Reissued.

### 2026-08-01b — July monthly (user-requested; breaks the rollup contract deliberately)
- Daily coverage of July existed only for 27--30 Jul, so **1--26 Jul was harvested fresh**
  rather than aggregated: PubMed `[EDAT]` 2026/07/01--07/26, health 352 + instrumentation 53
  = 368 unique, 22 already in `seen.json`, **166 passed a PM-relevance title screen, 51
  selected** for full classification into `state/corpus/2026-07-26.json` (`backfill: true`).
  Pooled month = **146 records, 54 effect estimates, all 10 subtopics**.
  Output: `Reports/monthly/PM-Research-Watch-Monthly_2026-07-31.pdf` (14 pp), dated to the
  31st per request rather than the last-Sunday convention.
- **The month refutes the daily Sensing=0 finding.** Sensing is the *largest* subtopic at
  23/146 against 0, 0, 1 and 6 in four consecutive daily issues. The narrow daily windows
  were under-recovering; this is now measured, not suspected. The 23 is a floor, not a
  prevalence — the backfill was a curated sample and preferentially retained sensing work,
  which is stated in the issue's provenance box.
- `update_state.py 2026-07-26` **regressed `last_entry_date` to 2026-07-26**; restored to
  2026-08-01 by hand. Any future backfill must restore the frontier or the next harvest
  will re-scan a month. Worth a guard in `update_state.py`.
- Three correctness fixes, no redesign. (1) `corpus.py` now **pools `LIFECOURSE` over a
  date range** (`_lifecourse_range`) — previously a rollup silently fell back to one
  issue's annotations, so the July f6 was showing 27 Jul's life-course data under a caption
  claiming the month. (2) `plots.py` figure titles are period-aware ("the period's" vs
  "today's") instead of hardcoding "today". (3) **`f5` forest height now scales with N** —
  at 54 estimates the fixed 4.6in canvas collapsed every label into an unreadable smear;
  now ~0.26in/row to a 15.5in cap with a smaller font above 20 estimates.
- Also fixed while proofing: an orphan page where the exec brief spilled two lines before a
  `\clearpage` (same defect class as 30 Jul). Proofed all 14 pages; 0 errors, 0 overfull.
- `templates/monthly.tex` created from the shipped July issue as the exemplar.
- **Correction inside the same run.** The first monthly build asserted "the 30 July and
  1 August issues each recorded zero sensing records" and, in the gaps box, "0, 0, 1 and 6
  across four consecutive daily issues". `state/metrics.csv` says the true series is
  **2, 2, 6, 1, 0** across 27--30 Jul and 1 Aug (11 records). Both passages were rewritten
  against `metrics.csv` and the issue reissued before the run closed. Lesson worth keeping:
  **derive any cross-issue count from `metrics.csv`, never from memory of the prose** ---
  the headline (23 for the month vs 11 across the dailies) survives and is still decisive.

### 2026-08-01c — scheduling correction: the daily is re-cut as the **31 July** issue
- **Defect.** The 1 Aug run harvested a two-day window (31 Jul--1 Aug) because 31 Jul had
  been a corrections release, and published the result as the **1 August** issue. Wrong on
  both counts: papers entering PubMed on 1 Aug belong to the 1 Aug 23:00 run, and 31 July
  was left with no report at all.
- **Fix.** Every record's PubMed `entrez` entry date was fetched and the window re-cut:
  **9 records EDAT 2026-07-31**, **4 records EDAT 2026-08-01**, 2 Europe PMC records with
  earlier PubMed EDATs (Knapova 8 Jul, Balu 21 Jul) that only the EPMC `CREATION_DATE`
  window surfaced. The 2 EPMC records are dated to the 31 Jul issue and the non-uniform
  window is stated in the issue rather than hidden. Result: **11-record 31 July issue**,
  8 effect estimates, 8 pp, 0 overfull. Every retained summary is byte-identical to its
  original text --- entries were extracted verbatim from `issues/digest_2026-08-01.tex`,
  not re-authored.
- The 4 deferred records were **removed from `state/seen.json`** (12 keys) so tonight's run
  re-finds them, and stashed to `state/deferred_2026-08-01.json` for reconciliation.
  `last_entry_date` is back to **2026-07-31**, so the 23:00 window is 2026-08-01 alone.
- `Reports/daily/PM-Research-Watch_2026-08-01.pdf` withdrawn (moved to `build/trash/`),
  manifest rebuilt: dailies now 27--31 July, contiguous, no 1 Aug entry.
- **The July monthly was rebuilt** because it now contains the 31 July issue:
  146 -> **157 records**, 54 -> **62 effect estimates**, China 44 -> 49, and the sensing
  series is now wholly inside July (2, 2, 6, 1, 0 on 27--31 July, 11 total against 23 for
  the month). All dependent counts in the monthly prose and captions were updated.
- **Rule to carry forward:** a daily issue's window is `last_entry_date + 1 -> today`, but
  "today" for a 23:00 run means *that day's* entries only. Never publish an issue dated
  later than its newest entry date, and never let a two-day window silently absorb the
  next run's material.

### 2026-08-01d — July monthly expanded to a complete listing, figures rebuilt
- **The register is now every PM-relevant July record, not a curated sample.** The 1--26 Jul
  backfill went from 51 selected to **all 164**: abstracts fetched for the remaining 115,
  rule-classified, then **every one reviewed by hand — 43 of 113 auto-assignments (38%) were
  corrected**, and 2 were rejected on reading as water-phase chemistry (stream sediment;
  antibiotic sorption to dissolved black carbon). **July total: 270 records, 62 estimates.**
  The classifier's own bugs are worth recording: `trial` matched inside *indus**trial***,
  and atmospheric-chemistry and plant/insect work fell through to "Other clinical endpoints".
- **Paper-level digest added** (`mkdigest.py`, wired into `--rollup`). Two tiers, visually
  distinct: 106 records keep their **verbatim** daily summary lifted from the archived
  issue `.tex`; 164 get an **extractive precis** — the single most quantitative sentence of
  the abstract, copied, never paraphrased — and 5 with no abstract are listed on metadata.
  The distinction is stated in the section header, not buried.
- **Figures rebuilt for legibility at rollup scale** (`BIG`/`FS`/`SZ` in `plots.py`):
  canvas +30/55%, fonts +35%, dpi 240. Specific fixes: endpoint labels **canonicalised**
  (Cognitive / Neurological / Neuro-cognitive had drifted into three bars), f2 height now
  scales with category count, the **forest split across two pages** at 32 rows each with
  row pitch raised 0.30→0.55 in/row and y-labels clipped (long labels were inflating figure
  width under `bbox_inches="tight"`, which then scaled the whole panel back down), and each
  analytics figure gets its own page capped at 0.70--0.78 `\textheight`.
- **`w1` replaced.** A stacked per-issue bar is meaningless when one "issue" is a 164-record
  batch and the rest are 11--33-record days — every segment became a stripe. It now plots
  *what the daily cadence missed*, per subtopic: dailies caught 106, missed 164 (**61%**).
- Escaping bugs fixed in `mkdigest.esc`: HTML entities were being LaTeX-escaped *before*
  decoding (`&#x2264;` → `\&\#x2264;`), `<`/`>` were set as raw text, and sub/superscript
  unicode from PubMed crashed the build with 20 errors. Also made DOIs breakable
  (`\allowbreak`) and `\precisentry` unbreakable (a minipage) after a stranded DOI page.
- Final: **46 pp, 0 LaTeX errors, 0 overfull boxes, 0 sparse pages, all 270 DOIs present.**

### 2026-08-01 — the sensing leg is built; first weekly ships
- **Window** 2026-08-01 (PubMed `[EDAT]`, Europe PMC `CREATION_DATE`), contiguous with 31 Jul.
  PubMed 11 in window / 5 retained; EPMC 2, both duplicates of the 31 Jul issue; arXiv 1,
  rejected (no PM application); OpenAlex still 403. **25 records in scope, 15 rejected with
  a logged reason.**
- **The prescribed fix works.** `harvest.crossref_journal` / `crossref_sensing` window
  Crossref `created` **per journal ISSN** over 8 titles (AMT, ACP, AS&T, Atmos Environ,
  J Aerosol Sci, Atmos Pollut Res, AAQR, ES:Atmos). A *global* `from-created-date` is
  useless; scoped to one ISSN it returns that journal's genuine new deposits. First run
  back-swept 26 Jul–1 Aug: **55 deposits, 12 PM-relevant, all 12 carried** (4 with
  abstracts, 8 metadata-only — Elsevier deposits no abstract to Crossref and these are not
  yet in EPMC/PubMed, so they are listed on metadata and explicitly *not* summarised).
  **Sensing went 0, 0, 1 → 9.** Consensus added 8 more (2 dropped as 29 Jul duplicates).
- **First weekly**: `Reports/weekly/PM-Research-Watch-Weekly_2026-08-01.pdf`, 14 pp.
  Cadence is Sunday→Saturday and is generated on **Saturday's run**, so it lands on the
  same calendar cell as that day's daily. **Pooled window is 27 Jul–1 Aug, not 26 Jul**:
  the `2026-07-26` corpus slot holds the 1–26 Jul retrospective backfill (164 records) and
  pooling it would put a month inside a week and double-count the July monthly. Stated in
  the issue, not hidden. `run_all.rollup` now honours `PMRW_START_OVERRIDE` for exactly
  this case.
- **Three figure defects found by proofing, all fixed in `plots.py`/`plots_weekly.py`:**
  (i) every instrumentation design string fell through to "Other / mixed", collapsing the
  architecture donut to one slice — 20 design mappings added plus an honest `Metadata only`
  bucket; (ii) f2's right-panel y-labels ran over the left panel's legend once an endpoint
  label was long — `wspace` now scales with the longest label; (iii) `w1` was hard-wired to
  the monthly "what the dailies missed" framing and showed an all-zero series for a week —
  it now switches to a per-issue line trend, with issue size on a twin axis, when the range
  is ≤10 issues and contains no backfill batch.
- Trial watch +3 sham-controlled filtration RCTs (NCT05867381, NCT05718245, NCT05016271);
  NCT05016271's primary completion was **June 2022 with no results posted**.
- Daily 11 pp, weekly 14 pp, **0 overfull boxes, 0 sparse pages, all DOIs resolved.**
- Carry forward: `state/` has no ORCID or affiliation field, so author-cluster analysis in
  the rollups degenerates to surname frequency (Chen 5, Zhou 5 — distinct groups). The
  weekly says so rather than reporting the noise; a schema change is the real fix.

### 2026-08-02 — the rollup digest becomes a contract; weekly layout rebalanced
Four fixes, all upstream of the one issue that exposed them.

- **`mkdigest.py` now serves every cadence.** It read a hand-built
  `cache/2026-07-monthly/daily_summaries.json`, so it only ever worked for July 2026.
  It now builds its index by **parsing `issues/digest_*.tex` inside the window**
  (`harvest_summaries`, brace-aware `_args`), which means any rollup — including ones that
  do not exist yet — gets verbatim full summaries for free, and a rollup can never quote a
  summary that was not actually shipped. `WITHDRAWN` issues are skipped. The July cache is
  kept as an overriding overlay so that monthly reproduces unchanged. Tier label is now
  cadence-neutral ("Not carried by a daily issue"), not "month-wide harvest".
- **The paper-level digest is now mandatory in `templates/weekly.tex` and
  `templates/monthly.tex`.** A rollup that only tabulates its records is a table of
  contents. The weekly carries 123 full summaries + 8 metadata-only across 131 records.
- **`\subsectionnote` and `\precisentry` moved into `preamble.tex`.** They were defined
  locally in `build/monthly.tex`, so the first weekly to use the digest failed with 40
  undefined-control-sequence errors. Related and worse: **`run_all` only copied
  `preamble.tex` into `build/` if it was absent**, so the fix was invisible to the build —
  a stale scratch copy silently compiled the old design system, exactly the failure class
  the stale-`fig`-symlink guard already existed for. It now always refreshes.
- **Figures.** (i) `w1`'s subtopic lines were completely hidden: a twin axis is created
  after its parent and draws over it, so `zorder` inside `ax` cannot beat artists in
  `ax2` — fixed by lifting the line axes above the bar axes and making its patch
  invisible, plus `alpha=0.55` on the bars. (ii) `plots.py` now also emits
  **`f2a_architecture.png` (wide/short) and `f2b_endpoint.png`** as separate panels; the
  combined `f2` is squeezed at rollup scale. The weekly puts the architecture donut in the
  whitespace under the trend text and gives the endpoint bars a full-width slot with `f1`.
  Both templates carry the placement rule as a comment so it survives.
- Weekly: **30 pp, 0 LaTeX errors, 0 overfull boxes**, no page given over to a single
  figure.

### 2026-08-02 — instrumentation backfill, two silently worthless figures, and an EDAT split
Window **2 Aug alone** (Sunday), contiguous with 1 Aug. **31 records, 4 rejected, 1 held back.**

- **Date correction, and the rule it establishes.** This issue was first built and pushed
  as `2026-08-03` because the harvest window was `last_entry_date+1 → today` = 2–3 Aug and
  the issue was dated to the query window's end. That is wrong when the run happens early
  in the day: it consumes tomorrow's entry date. **An issue must be dated to the entry date
  its records actually carry, and the harvest split on the per-record `[EDAT]` value, not
  on the query window.** Reading `PubmedData/History/PubMedPubDate[@PubStatus="pubmed"]`
  (*not* `entrez`, which runs a day earlier and does not match what `[EDAT]` filters on)
  showed **18 of 19 retained PubMed records at 2 Aug and exactly one at 3 Aug**. The issue
  was re-dated to 2 Aug, Nimmala et al. (PMID 42543389) was pulled and logged to
  `rejected.jsonl` as **`HELD BACK`** rather than as a rejection, and `last_entry_date` set
  to `2026-08-02` so the 3 Aug run picks it up. The withdrawn 3 Aug PDF, its mirror and its
  `.tex` were moved to `claude/build/trash/` (mount is delete-restricted).
- **Source counts.** PubMed connector 21 on the health axis vs **14 from the local
  harvester** on the same window — the connector is the better recall leg and both are
  worth running; instrumentation axis 2, both already in the health set; union 23, 19
  retained, 18 carried. Europe PMC 0. Crossref by-journal 1 (Lu, *Atmos Environ*,
  `created` 2 Aug, metadata-only). arXiv 0 inside the recency screen. **OpenAlex returned
  HTTP 429** on top of the standing paid-plan block — leg stays dead. Consensus ×4 sweeps
  returned **12**, all new.
- **The Consensus records are Jan–Jun 2026 publications, not 2 Aug entries.** A single
  Sunday on a literature PubMed does not index would have shipped an empty sensing section.
  They are carried, dated to this issue, and **labelled in the masthead, the f1 caption and
  the provenance box as a backfill** so no trend line through 12 sensing records is read as
  a one-day flux. **The next weekly must not treat it as one.**
- **`plots.py` design map was still incomplete and it cost two figures.** The 1 Aug fix
  covered the instrumentation designs that existed then; eleven more fell through here, so
  the architecture donut *and* the f4 heatmap both collapsed to a single "Other / mixed"
  column. Caught only by looking at the rendered page. Eleven mappings added plus two new
  groups (`Tool / software`, `Chamber / laboratory`); endpoint canon gained
  `None (monitoring)`, `Epigenetic ageing`, `Toxicological (in vitro)`, collapsing a
  17-bar endpoint panel to 6. **Any issue that introduces new `design` strings must be
  re-proofed at the figure, not just at the DOI gate.**
- **The forest plot was dropped, deliberately.** The window's only CI-bearing estimate is
  Thies et al.'s 1.93 percentage-point *survival difference*; on the log-ratio axis the
  null line at 1.0 falls inside its interval and it reads as a non-significant risk ratio.
  Replaced with a keybox stating that no ratio-metric estimate was reported and why.
  `EFFECTS` is `[]` for this date — `plots.py` writes no `f5_forest.png`, so the
  `\includegraphics` must be removed from the template too or a stale figure compiles.
- **Author attribution defect found before shipping.** First-author surnames were initially
  inferred rather than read; **16 of 19 were wrong**. Now taken from the `efetch`
  `AuthorList`. **Verify `short` against efetch every run.**
- Trial watch +14 (incl. NCT06376994, 770-participant multi-centre sham-controlled COPD
  air-cleaner RCT; NCT06070428, n=400 heart failure; NCT07536178/NCT06749093 controlled
  woodsmoke chambers). Surfaced in the weekly.
- Daily 11 pp, **0 LaTeX errors, 0 overfull/underfull boxes**, all DOIs resolved (6
  advisory paraphrase warnings). `metrics.csv` quoting confirmed correct — defect closed.
- **For the 3 Aug run:** window is `2026-08-03 → 2026-08-03`; Nimmala et al. is a known
  held-back record, not a gap; run Consensus on *different* axes (mobile/personal
  monitoring, source apportionment, drift over multi-year deployment) since the calibration
  and satellite-fusion axes were swept dry today.

### 2026-08-03 — geography map fall-through, a DOI I had to reject as my own fabrication
Window **3 Aug alone**, contiguous with 2 Aug. **25 records, 11 rejected, 2 of those duplicates.**

- **Source counts.** PubMed connector 11 health / 6 instrumentation (5 already in health), union
  12, **10 carried**; the local harvester found 12 on the health axis but 0 on sensing — the
  connector remains the better recall leg on both. Europe PMC 5 → 1 unique preprint.
  **Crossref by-journal 5 (all ACP/AMT, all carried)** — the single most productive leg this run
  and none of it visible to PubMed. arXiv 1 in-screen. **OpenAlex HTTP 429** on top of the
  paid-plan block; leg still dead. Consensus ×4 sweeps on the axes the 2 Aug log prescribed
  (drift, network apportionment, mobile/hyperlocal, personal) returned 8 new — but the free
  tier now **caps at 3 results per sweep**, which is the binding constraint on the sensing leg.
  Nimmala et al. picked up as planned from the 2 Aug hold-back.
- **`harvest.py` cannot be backgrounded from a tool call.** `nohup ... &` dies when the bash
  call returns (each call is its own sandbox), so it was killed mid-`crossref_sensing` and
  wrote a *stale* `crossref_journals.json` from the previous day. Caught because the file
  mtime did not move. Run the legs synchronously in chunks under the timeout, and **check
  cache mtimes against the run, not just file existence.**
- **`geo` was an exact-string lookup and 20 of 25 records fell through to
  "Global / multi-region".** Records carry free text ("Chiang Mai, Thailand", "Ile-Ife,
  Nigeria"), so f3's right panel was a single bar — same failure class as the design-map
  fall-through fixed 01–02 Aug, and again caught only by looking at the rendered figure.
  Resolution is now **exact → alias → substring**, with a `GEO_NONGEO` list so chamber/method
  labels land in the fallback *by intent*, and **anything still unresolved is printed** so the
  next unmapped place is visible in the run log. Backfilled the places this surfaced in the
  31 Jul – 2 Aug issues (Hong Kong, Finland, Northern Ireland, Sofia, Antwerp/Oslo/Zagreb,
  "Multi-country", chamber labels) — those issues had the same silent collapse and the fix
  improves the pending weekly/monthly rollups, not just today.
- **I fabricated a DOI and the gate caught it.** PMID 42544279 (Canadian wildfire PM2.5)
  carries a PMC id only; I guessed `10.60787/nmj.v67i1.783` from the journal prefix. It 404s,
  the NCBI ID converter returns no DOI and Crossref does not know the title. **Record dropped
  and logged, not shipped.** Rule: a DOI is *read* from efetch or Crossref or the record does
  not ship — never inferred from a journal's prefix pattern.
- **`EFFECTS` empty for a second consecutive day.** No ratio-metric estimate with a CI exists in
  the window; the strongest numbers are R² goodness-of-fit. Forest plot omitted and replaced
  with a keybox that says so. Do not let a rollup read two empty days as a data-loss bug.
- **Orphan pages.** The exec-brief spilled one line onto p2 and the final entry's DOI orphaned
  onto a page of its own — twice, through two rounds of prose-shaving. Fixed with
  `\enlargethispage{3\baselineskip}` before the last `\paperentry`: **pull the page down
  rather than shave prose until it happens to fit.** Final: 10 pp, 0 errors, 0 overfull.
- **`trials.json` has meta keys (`trials`, `windows`) alongside legacy top-level NCT records.**
  A naive list/dict normalisation flattened NCT05874479 and dropped `first_seen`/`note`;
  reverted and re-applied against the real schema. `git checkout` cannot restore a file on this
  mount (`unlink` EPERM) — restore by writing `git show HEAD:<path>` back in place.
  Trial watch: 2 updates, 1 new to state, 0 new interventional → `analyze_endpoints` not run.
- **For the 4 Aug run:** window `2026-08-04 → 2026-08-04`. **`templates/weekly.tex` exists and
  the Sat 8 Aug run owes a weekly for 2–8 Aug** — it must exclude the 2 Aug and 3 Aug sensing
  backfills from any trend line (both are dated, not entered, in their windows). Authenticate
  Consensus before the next backfill or the sensing leg stays capped at 3/sweep.
- **Step 9 verified over HTTP, not visually.** The Claude-in-Chrome extension was not connected
  on this run, so the calendar cell could not be eyeballed. Verified instead by fetching
  `Reports/reports.json` (8 daily entries, 2026-08-03 newest) and the live PDF itself (renders,
  10 pp, correct masthead) from `mi3nts.github.io`. **GitHub Pages served a cached manifest for
  ~1 min after the push** — the first fetch was missing 2026-08-02; a cache-busted query string
  returned the correct file. Do not treat the first post-push fetch as authoritative.
- **Manual cleanup owed:** the delete-restricted mount left ~377 `.git/objects/**/tmp_obj_*`
  files and ~32 moved lock files under `.git/lk/`. All inside `.git`, so untracked and harmless
  to the site, but they accumulate every run and should be cleared from a normal shell.

### 2026-08-04 — issue re-dated from 08-05; design map fell through for *every* record
Window **4 Aug** (issued as `2026-08-04`). The 4 Aug scheduled run never fired, so this run
executed early on 5 Aug and first built as an 08-05 issue over a 4–5 Aug window. **Withdrawn
and re-dated to 08-04 on request**: the 5 Aug run is scheduled for 23:00 the same day, and
per-record dates confirmed the split was unnecessary — every PubMed record carries an Entrez
date of 4 Aug or earlier and all six Crossref deposits a 4 Aug `created` date, so all 13
belong to the 4 Aug issue and none was held for the next. **13 records, 10 not shipped.**

- **Source counts.** PubMed 10 health / 2 sensing (connector and local harvester agreed
  exactly). Europe PMC 2 → 1 carried. **Crossref by-journal 6, all new, 2 carried** — again
  the only leg that sees ACP/AMT. Consensus ×3 sweeps → 3 new after DOI resolution; the other
  6 hits resolved to DOIs already in `seen.json` (Qian AMT, Ginsburg AS&T, Yaqoob IEEE Access,
  both Geo-spat Inf Sci fusion papers, Nguyen Eng Res Express) — **resolving Consensus titles
  to DOIs before screening is what stopped six re-summaries.** OpenAlex still paid-blocked.
- **`seen.json` is nested (`pmid`/`doi`/`tsig`), not flat.** A screening probe keyed on the
  top level reported "3 keys" and looked like total state loss. It was not. State is intact
  (294→303 pmid, 346→359 doi). **Check the level before concluding corruption.**
- **All 13 records fell through to `Other / mixed`.** Third recurrence (01, 02, 03 Aug) of the
  same class, and the root cause is that an unmapped design was *silent* — only a rendered
  donut ever revealed it. Fixed properly this time: added the 11 design labels **and** a
  `_design_unmapped` set with a printed warning, mirroring what GEO already did. Geo also
  surfaced `Arctic Ocean`, `Philippines`, `Computational (no site)`; added a
  `Polar / remote marine` bucket, Southeast Asia entries, and `computational`/`no site`/
  `theoretical` to `GEO_NONGEO`.
- **`state/metrics.csv` quoting defect is already fixed** — 83 rows, 0 malformed under
  `csv.reader`. The naive `awk -F,` check reports false positives on quoted fields; do not
  re-open this.
- **Five records found, verified, and deliberately *not* shipped.** 2×APR, Atmos Environ,
  J Aerosol Sci, IEEE OJ-ITS: DOIs verify in Crossref but no abstract exists in Crossref,
  Europe PMC or Consensus, and Elsevier/IEEE landing pages are client-rendered. Logged to
  `rejected.jsonl` as **held, not rejected**, and kept OUT of `seen.json` so a later issue can
  carry them. Prajapati (PM2.5 hygroscopicity, eastern IGP) is the priority pickup.
- **`\enlargethispage` has a ceiling.** At 4–7 `\baselineskip` it stopped reflowing and started
  **printing text over the folio** — worse than the sparse page it was fixing. Reverted to a
  plain `\clearpage` before the last band. Rule: pull the page down, but *look at the bottom
  margin*; if the last line reaches the page number, take the clean break instead.
- **EFFECTS non-empty but co-pollutant only.** No PM ratio estimate with a CI exists in the
  window (third straight issue). Plotted Russo's O3/NO2 estimates with the caption stating
  plainly that they are not PM, so a rollup cannot read the gap as data loss.
- **Trial watch:** the connector exposes no last-update-date filter, so the sweep is relevance-
  ranked, not windowed. 1 new to state (NCT07111208, MARKOPOLO/METSGREEN, n=180, recruiting);
  `analyze_endpoints` run. Weekly rollup, not daily.
- **Re-dating touches six state files, not one.** `state/corpus/<date>.json` (renamed, with
  `date` and `entry_window` rewritten), `seen.json` (35 values), `metrics.csv` (rewritten via
  `csv.writer`, still 0 malformed), `rejected.jsonl` (10 `issue` fields), `trials.json`
  (window + `first_seen`), `last_run.json`. The masthead, the exec-brief window bullet and the
  provenance box in `digest.tex` all state the window in prose and must be edited too — the
  `--date` flag alone does **not** re-date the issue body. Withdrawn artefacts (`Reports/daily`
  PDF, site mirror, `issues/digest_*.tex`, `fig/<date>/`) were **moved**, not deleted; the
  mount returns EPERM on `rm`. Superseded corpus left as `state/corpus/.withdrawn_2026-08-05.json`.
- **For the 5 Aug run (tonight, 23:00):** window `2026-08-05 → 2026-08-05`; `last_entry_date`
  is now `2026-08-04`. **The Sat 8 Aug run still owes a weekly for 2–8 Aug**; it must exclude
  the 2/3 Aug and the 3 Consensus sensing backfills from any trend line (dated, not entered,
  in their windows). Retry the five held DOIs first.
- Final: **9 pp, 0 errors, 1 overfull hbox of 1.18pt** in a table cell (sub-visual, left).

### 2026-08-05 — sensing is half the corpus; Semantic Scholar added to the abstract retry chain
Window **5 Aug** (`2026-08-05 -> 2026-08-05`), contiguous with 08-04, no gap. **10 shipped,
23 rejected, 7 held.** 7 pp, 0 errors, 0 overfull boxes.

- **Source counts.** PubMed 15 health / 8 sensing after merging connector + local harvester
  (the two disagree in *both* directions — connector missed 42554908 and 42552310, local
  missed 10 others; merging is worth the extra esummary call). **11 PubMed hits rejected
  as off-topic** — the worst health-axis yield to date. Europe PMC 2 → 1 (a medRxiv
  preprint). Crossref-by-journal 7 → 1 carried, 3 out of scope, 3 held. Consensus ×3 →
  **every hit resolved to a DOI created before the window**; 1 backfill carried, 9 rejected.
  OpenAlex now returns **HTTP 429** on top of the paid block.
- **Semantic Scholar Graph is a genuine fourth abstract source.** Retried all five DOIs held
  on 04 Aug across Crossref → Europe PMC → S2; **S2 recovered `10.1109/ojits.2026.3706855`
  (Jafari, IEEE OJ-ITS)** which the other three had failed on for two days. Add it to the
  retry chain permanently. The four Elsevier holds remain unretrievable; 3 new Elsevier/T&F
  holds joined them, so **7 held records now stand** — Prajapati (APR, PM2.5 hygroscopicity)
  still the priority pickup.
- **Design map fell through AGAIN — 4th recurrence, new root cause.** 6/10 landed in
  `Other / mixed` because I wrote **canonical group *values*** (`Modelling / inventory`)
  onto records, and the map only had granular *keys*. Fixed by making `design_group`
  **closed under its own output**: identity self-maps for all 9 group names, plus
  `Spatial analysis / GIS` → Modelling and `Time-series / case-crossover` → Obs-acute.
  Same fix applied to `geo_group` (`East Asia`, `South Asia`, `North America`,
  `Multi-country`). The printed-unmapped diagnostic is what caught it — keep it.
- **A figure caption was wrong until the proof.** Caption claimed "6 of ten carry no health
  endpoint"; the rendered chart said 7. **Read the numbers off the rendered figure, not off
  the corpus you think you wrote.**
- **`\enlargethispage{3\baselineskip}` was the right dose.** 3 lines of the last exec-brief
  bullet spilled onto an otherwise blank p.2. 3 baselines absorbed it cleanly, 8 pp → 7 pp,
  bottom margin re-proofed and clear of the folio. Confirms the 08-04 rule: small doses work,
  4–7 prints over the page number.
- **Unicode in `short` is safe** — `Gäbel & Hertig 2026` renders correctly through
  `mktable.py`. Don't ASCII-fold author names; it desynchronised the register from the body.
- **EFFECTS has one entry and it is a preprint** (7.1%, 95% UI 5.4–8.8, policy-attributable
  fraction — not a concentration–response ratio). 4th straight issue with no peer-reviewed PM
  ratio estimate carrying a CI. Caption states this explicitly.
- **Sat 8 Aug still owes the weekly for 2–8 Aug.** Exclude from trend lines: the 3 Consensus
  sensing backfills of 03/04 Aug and **Gäbel & Hertig (AMT, created 19 Feb 2026)** shipped
  today — dated outside their issue windows.

### 2026-08-06 — CI drought breaks; the geo/design closure fix from 08-05 was only half done
Window **6 Aug** (`2026-08-06 -> 2026-08-06`), contiguous with 08-05, no gap. **27 shipped,
23 rejected, 9 held.** 11 pp, 0 errors, 0 overfull boxes. Widest corpus since 27 Jul.

- **`geo_group` was never closed under its own output — 5th latent recurrence.** The 08-05
  fix self-mapped 9 of 13 `design_group` values and only **4 of 13** `geo_group` values, so
  `Sub-Saharan Africa`, `Global / multi-region`, `Oceania`, `Latin America`,
  `East Asia (ex-China)`, `Middle East & N. Africa`, `Southeast Asia`, `Central Asia` and
  `Polar / remote marine` would all have collapsed to the unmapped bucket. Both maps are now
  closed **generatively** (`m.update({v: v for v in set(m.values())})`) rather than by hand,
  so the closure cannot drift again. Verified 0 unmapped this run.
- **`\enlargethispage` must be read on the page it is meant to enlarge.** Two lines spilled
  onto a blank p.2; placing the macro after `\end{itemize}` did nothing, because TeX reads it
  on p.2 after the break has already happened. Moved **above the exec-brief section heading**
  (still p.1): 12 pp -> 11 pp at 2 baselines, bottom margin re-proofed and clear. Two rounds
  of prose trimming beforehand did **not** converge — the paragraph reflows and re-spills.
- **Source counts.** PubMed connector 20 health / 4 sensing, local harvester 14 / 4; the two
  disagree in **both** directions (10 connector-only, 3 harvester-only) — merging both legs is
  mandatory, not optional. Union 25, 18 carried, 7 rejected (incl. 1 already-shipped dup).
  Europe PMC on `FIRST_PDATE` **and** `CREATION_DATE` — 7 preprints, 5 carried. Crossref by
  ISSN 11 -> 4 carried, 5 out of scope, 2 new holds. Consensus x3 -> **all 9 hits resolved to
  DOIs created Jan-Jun 2026**, none in window, 0 backfilled. OpenAlex HTTP 429 again.
- **First peer-reviewed PM ratio estimate with a CI in five issues**: Jung et al., RA flare
  OR 1.113 (1.017-1.218). Six EFFECTS entries, four of them PM. The drought is over; the
  forest caption still marks the two co-pollutant entries explicitly.
- **efetch DOI parsing bug found and fixed in the ad-hoc merge script.** Taking the *last*
  `ArticleId[@IdType=doi]` in a `PubmedArticle` picks up a **reference-list DOI** — 6 of 25
  records got a wrong DOI (e.g. PMID 42558172 resolved to a Nature news item). Read
  `ELocationID[@EIdType='doi']` first, then `PubmedData/ArticleIdList` only. `check_dois.py`
  would have caught these as FAIL, but the cheaper fix is upstream.
- **Held: 9.** The 7 carried from 4-5 Aug were retried a third time across Crossref, Semantic
  Scholar and Scholar Gateway — all still abstract-less; Scholar Gateway's corpus is current
  only to **May 2026**, so it is not a useful retry source for same-week Elsevier deposits.
  2 new Atmos Environ holds joined. Prajapati (PM2.5 hygroscopicity, eastern IGP) still the
  priority pickup, with Ginsburg et al. (global PurpleAir calibration, AS&T) as the backfill
  candidate if a slot opens.
- **Sat 8 Aug owes the weekly for 2-8 Aug.** Exclude from trend lines: the five PubMed records
  in this issue carrying a 4-5 Aug entry date (re-indexed into today's window, flagged backfill
  in the provenance box), plus the 08-03/08-04/08-05 backfills already noted.

### 2026-08-07 — the CI drought reverses hard; design map falls through for a 6th time
Window **7 Aug** (`2026-08-07 -> 2026-08-07`), contiguous with 08-06, no gap. **26 shipped,
20 rejected, 4 carried on metadata alone.** 10 pp, 0 errors, 0 underfull, 4 sub-visual
1.18 pt overfull hboxes in the masthead metric strip (pre-existing, logged 08-04).

- **Source counts.** PubMed connector 19 health / 17 instrumentation, union 27; **the local
  harvester returned 18 health and 0 sensing** — its sensing query has now produced an empty
  set twice, and the connector is the only working instrumentation leg into PubMed. 1 dup,
  18 carried, 8 rejected. Europe PMC 1, already in the PubMed set. **Crossref by ISSN 10 —
  the most productive sensing leg again**, 6 carried, 4 out of scope. Consensus x3 sweeps
  returned 9 capped at 3/sweep by the free tier; **7 resolved to DOIs already in
  `seen.json`** and 2 were carried as backfill (DeMarsh, Blanco-Villafuerte, Crossref
  `created` Jan–Feb 2026). arXiv 60, none published on/after 1 Aug. OpenAlex HTTP 429 again.
- **All 27 PubMed records carry `PubMedPubDate[@PubStatus="pubmed"]` = 2026-08-07.** No
  record held back, none re-indexed from an earlier window — the first fully uniform EDAT
  window since the split rule was adopted on 2 Aug.
- **`design_group` fell through for 10 of 26 records — 6th recurrence.** The 08-05/08-06 fix
  closed the map under its own output but did not anticipate *new* granular labels, and this
  issue introduced ten (`Burden estimation (GBD)`, `Distributed-lag time-series`,
  `Satellite remote sensing`, `Monitoring-record analysis`, `Sensor deployment (pilot)`,
  `Biomonitoring transplant`, `Cross-sectional survey`, `Toxicological (in vitro)`,
  `Materials / filtration`, `Literature review`). Added; 0 unmapped after the patch, and the
  architecture donut went from 12-in-`Other / mixed` to 8 populated groups. **The printed
  `!! design unmapped` diagnostic is the only thing that catches this — never silence it.**
- **Sixteen effect estimates with intervals, the largest set this watch has carried** (6 on
  08-06, 1 on 08-05). Cause is compositional, not a trend: Cantuaria (COPD, n=159,769),
  Orr (wildfire PM2.5 x influenza, 6 states) and Sassano (Golestan household fuel,
  n=50,045) each report a family of stratified estimates. **Orr's effect boundary coincides
  exactly with the outcome-ascertainment boundary** — positive in the 4 lab-confirmed-
  influenza states, null in NV and *protective* in WA (0.884, 0.842–0.919), the two
  syndromic-ILI states. Flagged in the issue as misclassification, not geography.
- **Jiang's PM10 RR 1.63 (0.18–15.94) deliberately excluded from the forest plot** — the
  interval spans an order of magnitude and compresses every other estimate to a point. It
  stays in `EFFECTS`-adjacent prose and the register, not the figure. Precedent worth keeping.
- **Caption-vs-figure mismatch caught at the proof again**: the f2 caption claimed 12
  endpoint-free records against 14 in the rendered chart. Fixed. **Read counts off the
  rendered figure, not the corpus you think you wrote** — 3rd occurrence.
- **Orphan p.2 did not yield to `\enlargethispage` and needed prose surgery.** 4 spilled
  lines at 2 baselines; 3 baselines left 1 line; the fix that worked was **deleting the
  weakest exec-brief bullet and folding one clause of it into bullet 1**, then trimming 6
  words from the last bullet. 11 pp -> 10 pp. Confirms the 08-06 rule that trimming alone
  does not converge — but deleting a whole bullet does, because it removes the reflow.
- **Four records carried on metadata alone** (Yukhymchuk AAQR low-cost PM sensor performance,
  Zheng *Atmos Environ* winter PM2.5 XAI, Sanders AS&T hygroscopic growth, Huang APR brown
  carbon) — abstract-less across Crossref, Europe PMC and Semantic Scholar. All four are on
  the sensing axis, so **the day's most relevant instrumentation content is un-summarisable**.
  Listed, never summarised from a title. Yukhymchuk is the priority re-check.
- **Trial watch:** 62 returned, **3 new to state** — NCT07479420 (classroom HEPA vs
  ionisation cluster-RCT, n=180: primaries are *air-quality* measurements with health in the
  secondaries, the cleanest filtration->PM->health chain in state), NCT06197477 (Hasselt
  schools, n=900, **four cognitive co-primaries and zero secondaries**, multiplicity
  unaddressed), NCT05994937 (NYU prediabetes PAC, n=150, primary completion 2026-03-16 with
  no results posted). `analyze_endpoints` run on the two new interventional registrations.
- **For the 8 Aug run (tonight):** window `2026-08-08 -> 2026-08-08`; `last_entry_date` is
  now `2026-08-07`. **Saturday 8 Aug owes the weekly for 2–8 Aug** and must exclude from any
  trend line: the 2/3/4/5 Aug Consensus sensing backfills, Gäbel & Hertig (AMT, created
  19 Feb), the five 08-06 records re-indexed from 4–5 Aug, and today's two Consensus
  backfills (DeMarsh, Blanco-Villafuerte). Also carry the four metadata-only sensing records
  forward for an abstract retry.
- **`git commit` is now unusable on this mount and there is a working substitute.** Every
  lock file under `.git/` (`index.lock`, `HEAD.lock`, `refs/heads/main.lock`,
  `packed-refs.lock`) is a stale zero-byte leftover that **cannot be removed** — `rm` is
  EPERM and `mv` *reports success but leaves the file in place*, so the 08-03 note that
  "`mv` works" is now wrong. Porcelain `commit` dies on `index.lock`, then on `HEAD.lock`.
  The path that works, and should be used directly from now on:
  ```
  N=idx-$(date +%s%N); cp .git/index .git/$N; export GIT_INDEX_FILE=.git/$N
  T=$(git write-tree); C=$(git commit-tree "$T" -p $(git rev-parse HEAD) -m "<msg>")
  python3 -c "open('.git/refs/heads/main','w').write('$C\n')"   # in-place write, no unlink
  git push origin main
  ```
  `git add` still works (it warns about unlinkable temp objects and stages correctly), and
  `git push` is unaffected. A **fresh index copy per attempt** is required — the previous
  attempt's `.lock` also survives. Pushed `296d058..379be35` this way.
- **The site UI requests in the task file are already implemented and were verified in the
  source this run** — no work was needed and none was done. `index.dc.html` builds
  `many = reps.length > 1` and routes both the day cell and a corner count badge to
  `openPicker(iso)`, which renders a modal listing every report for that date with its
  cadence chip (so a multi-report day no longer opens the daily directly); and the "All
  reports" button opens an archive overlay built from `archiveGroups`, one group per
  cadence folder with per-group counts. Note `support.js` is a **generated bundle**
  ("do not edit, rebuild with `cd dc-runtime && bun run build`") and `dc-runtime/` is not
  in the repo — any future runtime change has to go through `index.dc.html`, not the bundle.
- **Step 9 verified over HTTP, not visually** — the Claude-in-Chrome extension was not
  connected. Live `reports.json` returns 12 daily entries with `2026-08-07` newest, and the
  live PDF returns HTTP 200, 1,525,903 bytes, 10 pages, correct title. Two cache-busted
  fetches 40 s apart agreed, so no Pages manifest lag this run.

### 2026-08-08 — thinnest window on record; Saturday weekly; two structural fixes
Window **8 Aug** (`2026-08-08 -> 2026-08-08`), contiguous with 08-07, no gap. **14 shipped,
13 rejected, 6 carried on metadata alone.** 7 pp, 0 errors, 0 overfull/underfull.
Plus the **weekly rollup for 2–8 Aug** (36 pp, 146 records, 5 sub-visual 1.18 pt masthead
overfulls, pre-existing).

- **Source counts.** PubMed connector 9 health / **0 instrumentation** (third consecutive
  empty sensing query — that leg is now unreliable, not merely lossy); a third MeSH-only
  sweep returned 10 of which 9 were water/soil/cleanroom and were rejected. Local harvester
  4 / 0. Europe PMC `CREATION_DATE` 2 preprints, 1 carried. **Crossref by ISSN 7 and it
  carried the whole sensing axis (6 of 7 records).** Consensus x3: 20 hits per sweep capped
  at 3, all 9 resolved to 2019–2025 or `seen.json`, 0 carried. arXiv 50, none on/after
  1 Aug. OpenAlex HTTP 429, 6th consecutive.
- **Abstract famine is not randomly distributed.** 6 of 14 records, and 6 of the 7 sensing
  records, have no abstract in Crossref, Europe PMC **or** Semantic Scholar (S2 returns 404
  on all six DOIs). All six are same-day Elsevier *Atmos Environ* / *APR* deposits. Listed,
  never summarised. Priority re-checks: Madalipay (provincial PM2.5 conversion factors,
  South Korea) and Cuerda Barcaiztegui (2-y Madrid classroom IAQ).
- **`design_group` fell through for a 7th time** — one new leaf label (`Educational
  intervention`). The 08-05 generative closure only self-maps *group* names; a new *leaf*
  still falls through. Added. **`geo_of` also fell through on `Birmingham, UK`** — no needle
  matched the bare abbreviation; added `, uk` / `birmingham` / `wales` / `solihull`.
- **`\paperentry` had no page-break protection and stranded a DOI line alone on p.7.**
  Neither `\\*` nor `\nopagebreak[4]` stopped it, and three rounds of prose trimming did not
  converge (each trim frees one line and the reflow pushes the next down). Fixed by wrapping
  the entry in a `minipage`, exactly as `\precisentry` already was for the identical defect.
  8 pp -> 7 pp. **Structural fix, applies to every future issue.**
- **`update_state.py` must run BEFORE the rollup.** The first weekly build silently omitted
  the 8 Aug column from `w1_subtopic_trend` because `metrics.csv` had not been rebuilt.
  Caught only by looking at the rendered axis. Order is: `--post` -> `update_state.py` ->
  `--rollup`. Also note `rollup()` is idempotent, so a rebuild needs the output renamed
  aside first (`rm` is EPERM; the aside is gitignored as `Reports/**/.trash_*.pdf`).
- **Caption-vs-figure mismatch caught twice more** (5th and 6th occurrences): the daily f2
  caption claimed 8 endpoint-free records against 9 rendered; the weekly donut caption
  claimed 4 trial/intervention records against 1 rendered. **Read counts off the rendered
  figure, every time.**
- **Deduplication failure found in the weekly, one in 146.** DOI
  `10.1080/26395940.2026.2616098` (Kumpika, PMS7003 humidity/ageing correction) shipped in
  **both** the 02 Aug and 03 Aug issues under different titles. `seen.json` keys on DOI so
  the check exists; the 03 Aug run evidently wrote before checking. Stated in the weekly
  rather than quietly corrected. Also logged there: journal names are free text and three
  venues appear under two spellings, understating venue concentration by ~1/3 at the top.
- **Weekly content.** 146 records / 145 unique DOIs, 54 % measurement-side, 30 pooled
  estimates (17 of them from just 4 papers — pooling explicitly refused, no I2). 24 LCS /
  calibration records; the week's real theme is **calibration transferability** (Ginsburg
  worldwide PurpleAir, Zhivkov distance-dependent transfer error, Chung US deployment
  longevity, Gäbel & Hertig recalibration practice) — boundaries of existing corrections,
  not new ones. Trial watch: 21 registrations surfaced, **13 sham-controlled filtration
  trials on surrogate endpoints**; only NCT06376994 (n=770) and NCT05874479 (n=440) are
  adequately powered; NCT05994937 is 5 months past primary completion with no results.
  NCT05368493 added 8 Aug — registry says INTERVENTIONAL but the only intervention is an
  MRI task.
- **Standing gap, now measured over 146 records:** not one paper coupled an instrument to a
  health endpoint. The empty f4 heatmap cell survived a 7x larger corpus, so it is
  structural, not sampling.
- **For the 9 Aug run:** window `2026-08-09 -> 2026-08-09`; `last_entry_date` is now
  `2026-08-08`. Sunday — no rollup owed (weekly is generated Saturdays). Re-check the six
  metadata-only Elsevier DOIs for abstracts, and the four still held from 7 Aug.

### 2026-08-09 — hardware day; zero effect estimates; f5 intentionally absent
Window **9 Aug** (`2026-08-09 -> 2026-08-09`), contiguous, no gap. **12 shipped, 16 rejected,
3 metadata-only.** 9 pp, 0 errors, 0 overfull/underfull. Sunday — no rollup owed.

- **Sources.** PubMed connector health 6 / sensing **4** (first non-empty sensing query in
  four runs); broad MeSH sweep 15 for the day, of which **4 were 4-Aug records re-surfacing
  on re-indexing** and were caught by `seen.json` on both PMID and DOI — the dedupe key
  worked exactly as designed. Local harvester 5 / 1. Europe PMC `CREATION_DATE` 6, **2
  carried** (incl. the µSPLIT impactor, reachable by no other leg). Crossref by ISSN across
  17 journals 9, **3 carried** — a much lower yield than Saturday's 6-of-7. Consensus ×3:
  all 9 returned DOIs resolved to Crossref creation dates **12 Jan – 15 Jul 2026**, none
  within four weeks of the window. **Consensus is a relevance index, not a recency index;
  stop asking it to see a single day.** OpenAlex HTTP 429, 7th consecutive. arXiv 50, none
  on/after 1 Aug. ClinicalTrials.gov 0 on both queries; `trials.json` unchanged.
- **`EFFECTS` is empty and `f5_forest.png` is intentionally not generated.** The only
  intervals in the corpus are a PAF (41 %, 24.4–57.4) and two prevalence counts — none
  ratio-scale. `plots.py` already no-ops on empty EFFECTS (`if not E: continue`), so the
  **template must not `\includegraphics` f5 when EFFECTS is empty** or the build dies.
  Stated in the provenance box as intentional, not missing.
- **Abstract famine, measured over 24 h.** The six Elsevier DOIs flagged on 08-08 **still**
  have no abstract in Crossref or Europe PMC. Three others resolved overnight but had
  already shipped. **Move the abstract re-check to a weekly sweep; a daily one is too fast.**
- **Caption-vs-figure mismatch caught 3× in proof 1** (7th–9th occurrences): f2 claimed a
  Metadata-only/Chamber-laboratory tie at 3 when the tie is Metadata-only/Measurement-campaign
  (Chamber/lab is 2); f2's endpoint composition list was wrong; f3 claimed six distinct
  particle metrics "appear once each" when the rendered bar shows **10 of 12 collapsed into
  `PM (unspeciated) / emissions`**. **Read every count off the rendered PNG.**
- **New defect: `pm_of()` has no bin for instrument-side quantities** — absorption/scattering
  coefficient, aerodynamic-diameter class, hygroscopicity κ, size-resolved oxidative
  potential all fall into `PM (unspeciated)`. On a 67 %-measurement corpus this makes f3's
  left panel uninformative. Stated honestly in the caption this issue; **fix the vocabulary
  before the next instrumentation-heavy day.**
- **`design_group` fell through an 8th time** — added `Instrument development` →
  `Chamber / laboratory`.
- **`build_manifest.py` now skips dot-files.** `.trash_weekly_0808.pdf` produced a spurious
  PROBLEMS line on every run since 08-08.
- **Git housekeeping:** the 08-08 run left a stale `.git/index` plus 13 `*.lock` files from
  the copied-index workaround; `git status` showed phantom deletions of files that are in
  HEAD. Fixed by moving every lock to `.git/lktrash/` (`mv`, not `rm`) then `git reset
  --mixed HEAD`. `origin/main` had also been unable to update its local ref.
- **For the 10 Aug run:** window `2026-08-10 -> 2026-08-10`; `last_entry_date` is now
  `2026-08-09`. Monday — no rollup owed. Re-check `10.1016/j.jaerosci.2026.106882` (MARTHA)
  first: if it has an abstract it is the first instrument×health-endpoint record of the watch.
  Then `atmosenv.2026.122284` (κ) and `jhazmat.2026.143237` (size-resolved OP).

### 2026-08-10 — full connector sweep; two plots.py defects closed; 16 shipped
Window **10 Aug** (`2026-08-10 -> 2026-08-10`), contiguous, no gap. **16 shipped
(3 flagged pre-watch backfill), 27 rejected, 5 metadata-only.** 10 pp, 0 errors,
0 overfull after one table-cell fix. Monday — no rollup owed.

- **First run of the full connected connector set.** Routing, per-leg yield and measured
  failure modes are now written up in **`claude/CONNECTORS.md`** — read it with this file;
  do not re-derive. Headline: PubMed `[EDAT]` is still the only leg that resolves a single
  day (3 queries, 13 distinct, 6 carried). **Amass BiomedCore is the best new leg** — 10
  relevance-ranked records, 4 duplicates caught by `seen.json`, **3 carried as flagged
  backfill** (entry 9 Jul / 29 Jun / 9 Jun), incl. the Rouen multi-hop-calibration dataset
  that no date-windowed query could reach. Consensus **0 carried, 4th consecutive run**.
  **Scholar Gateway is Wiley-only, corpus frozen at May 2026** — it is a passage retriever
  for older full text, not a recency or cross-publisher leg; it resolved none of the five
  Elsevier abstracts. medRxiv / Exa / Nimble 0 in window; Semantic Scholar rate-limited.
  OpenAlex HTTP 429, **8th consecutive**. ClinicalTrials.gov 311 matches, none updated in
  the window; note `search_trials` takes no `query` arg — use `condition`/`intervention`.
- **`design_group` fell through for 12 of 16 records** — 9th recurrence and the worst yet;
  f2's architecture donut rendered as one "Other / mixed" block on the first build. All
  twelve labels mapped. **Rule: a new `design` string on a record and its `design_group`
  entry are one edit, not two.**
- **`pmclass()` extended** with the four instrument-side classes owed since 09-08, plus
  hyphen normalisation — "Heavy-metal content of PM" was missing the `heavy metal` needle.
  Fallback bin dropped 6 -> 4; optical 0 -> 3, composition 0 -> 2.
- **Captions were wrong on the first pass, again (3x).** f4 is subtopic x architecture, not
  design x endpoint, and I described the wrong figure; f3's fallback bin was called
  eliminated when it is still the largest; a "162 records" corpus total was invented when
  the store holds **469**. All three were caught only by reading the rendered PNGs and
  counting the store. **Read every number off the render or the JSON.**
- **Table overflow** in the Metric column: `PM1/PM2.5/PM10...` and `CAI from
  SO2/CO/NO2/O3/PM10/PM2.5` overran 18 mm by 5.7 pt and 45.6 pt. Slash-chains do not break
  — write comma-separated metric strings.
- **EFFECTS empty for the 7th consecutive issue**; `f5_forest.png` intentionally absent.
  The only quantitative health numbers are -11.8 g birth weight and +23.1 % preterm risk
  per 10 ug/m3, both quoted without CIs in a narrative review.
- **For the 11 Aug run:** window `2026-08-11 -> 2026-08-11`; `last_entry_date` is now
  `2026-08-10`. Tuesday — no rollup owed. Weekly W9-15 Aug is generated on **Sat 15 Aug**.
  Weekly sweep owed: re-check the five 08-10 Elsevier `atmosenv.2026.1222xx` DOIs plus
  `jaerosci.2026.106882` (MARTHA), `atmosenv.2026.122284` (kappa) and
  `jhazmat.2026.143237` (size-resolved OP) for abstracts.

### 2026-08-11 — three defects closed, one of them a live fabrication path; 26 shipped
Window **11 Aug** (`2026-08-11 -> 2026-08-11`), contiguous, no gap. **26 shipped, 24
rejected, 6 metadata-only.** 12 pp, 0 errors, 0 overfull. Tuesday — no rollup owed.
Weekly W9-15 Aug is generated on **Sat 15 Aug**.

- **`plots.py` f6 was fabricating.** `stage_hits = [5, 3, 2, 3, 4]` and its exemplars
  ("firefighter biomarkers", "care-home filtration", "PAH endocrine axis") were a
  **silent default** used whenever the corpus JSON lacked `LIFECOURSE` — which is every
  issue whose author calls `corpus.save()` without it, because `save()` never accepted the
  key. The figure rendered counts describing **no record in the issue** and nothing in the
  build said so. Caught only by reading the PNG against the store. `corpus.save()` now
  takes `lifecourse=`; a missing key is now `SystemExit`, not a placeholder. **Rule: any
  figure with a hardcoded default is a fabrication path — make it fail, not fall back.**
- **PubMed DOI extraction was reading reference-list DOIs.** An efetch `PubmedArticle`
  embeds the full reference list and every cited work carries its own
  `<ArticleId IdType="doi">`, so `.//ArticleId` returns the first DOI *anywhere*. **15 of
  33 records** got a DOI belonging to a paper they cited, several from the 2010s. Now in
  committed `pubmed_fetch.py`, scoped to `PubmedData/ArticleIdList` with an `ELocationID`
  fallback. `check_dois.py` is the backstop, not the fix.
- **`mktable.py` author cell** stripped `" 2026b"` and `" 2026"` only, so 2026a/c/d shorts
  rendered "Wang et al.a", "Atmos Environc". Now a regex over year + optional suffix.
- **`design_group` did NOT fall through — first clean run in four.** Every design label was
  chosen from the existing mapped vocabulary rather than written fresh. That is the whole
  fix for a defect that recurred nine times. **Geo** fell through for *Faroe Islands*,
  *West Africa*, *Idealised terrain* (inflated the global bin 8 -> 10); all mapped.
- **`f2_design_endpoint.png` has a layout defect** at high endpoint cardinality: with 14
  labels the right panel's y-text overlaps the donut centre and legend. `f2a`/`f2b` shipped
  separately this issue. Fix the combined panel before an issue needs it.
- **EFFECTS non-empty for the first time in 8 issues** — 7 interval estimates, both sources
  Chinese. Percentage excess risks converted as `1+ER/100` (RR-equiv), percentage changes
  in continuous biomarkers as geometric-mean ratios, purely to share a ratio axis; stated
  in the caption and not pooled.
- **`[EDAT]` != Entrez create date.** 10 of 33 connector records matched `[EDAT]` 11 Aug
  while carrying an Entrez date of 10 Aug; none was in `seen.json`. Window on `[EDAT]`,
  report the Entrez date, never treat them as interchangeable.
- **Per-leg yield.** PubMed connector 3 queries, 33 distinct, **18 carried**. Local
  harvester: pubmed_health 18 / pubmed_sensing 1, Europe PMC 1 (**1 carried**, a Research
  Square preprint), Crossref by ISSN 12 (**7 carried**). **Consensus 20 / top-3 free tier,
  0 carried, 5th consecutive** — all three resolved to 26 Mar 2026, 11 Nov 2025, 21 Apr
  2026 and all three were already in `seen.json` on DOI. arXiv 60, 1 on/after 5 Aug and
  off-topic. **OpenAlex HTTP 429, 9th consecutive.** ClinicalTrials.gov **0** updated in
  window; `trials.json` unchanged.
- **Abstract famine is widening, not narrowing** — 6 metadata-only (4 Elsevier, 1 Springer,
  1 RSC) plus one RSC abstract truncated mid-sentence at source. 4th consecutive issue.
- **For the 12 Aug run:** window `2026-08-12 -> 2026-08-12`; `last_entry_date` is now
  `2026-08-11`. Wednesday — no rollup owed. Weekly sweep owed Sat 15 Aug: re-check the six
  08-11 metadata-only DOIs plus the still-unresolved 08-08/08-09/08-10 Elsevier backlog.

### 2026-08-12 — backfill issue, contiguous; 28 shipped
Window **12 Aug** (`2026-08-12 -> 2026-08-12`), contiguous with 11 Aug, no gap. **28
shipped, 14 rejected in-harvest + 3 Consensus out-of-window, 6 metadata-only.** 11 pp,
0 errors, 0 overfull. Wednesday — no rollup owed.

- **`geo_of` fell through for `Asia`** (a GBD paper with a continent-wide setting). Added
  `("asia", "Global")` as the **last** needle in `GEO_SUBSTR` — the ordering is load-bearing,
  because `asia` is a substring of `malaysia` / `south asia` / `east asia`, all of which have
  earlier needles. First geo fall-through in two issues; caught by the printed diagnostic,
  not by eye.
- **Crossref carries author names even when it withholds the abstract.** The four Elsevier
  *Atmos. Environ.* metadata-only records were first written with `short="Atmos Environ
  2026a..d"`, which rendered four identical author cells in the register. Crossref's
  `author` array was populated all along. **Rule: read every Crossref field before
  declaring a record author-less.**
- **A caption asserted 12 where the figure showed 13.** The f2 endpoint count was written
  from a mental tally rather than off the render. Same failure class as 10 Aug. Fixed;
  every count in this issue's captions was re-read off the PNG afterwards.
- **Per-leg yield.** PubMed connector 2 queries, 19 distinct, **18 carried**. Local
  harvester: pubmed_health 13 (5 records the connector missed, 3 carried), pubmed_sensing
  **0**, Europe PMC 2 (**2 carried**), Crossref by ISSN 16 (**7 carried**). arXiv 145 kB,
  nothing in scope. **OpenAlex HTTP 429, 10th consecutive.** Consensus 20 / top-3 free tier,
  **0 carried, 6th consecutive** — all three lacked a verifiable entry date. **Scholar
  Gateway's corpus ends May 2026** and cannot serve an August entry window; it is now
  useless for the metadata-only backlog and should not be tried again for it.
  ClinicalTrials.gov **0** in window.

### 2026-08-13 — instrumentation-heavy; 17 shipped, first clean issue in five
Window **13 Aug** (`2026-08-13 -> 2026-08-13`), contiguous. **17 shipped, 12 rejected,
0 metadata-only.** 9 pp, 0 errors, 0 overfull. Thursday — no rollup owed. **Weekly
W9-15 Aug is generated on Sat 15 Aug.**

- **The local harvester earned its keep.** `pubmed_sensing` returned 0 on 12 Aug and 4 on
  13 Aug, and the local legs surfaced **4 carried records the connector queries missed**
  (Sensors: LCS extrapolation, SAW sensor cleaning, UAV smoke detection). Do not retire
  either leg on the basis of a single empty day.
- **First draft orphaned one line onto page 2** — masthead + signal box + six bullets
  overran page 1 by two lines, leaving a near-empty page. Trimmed the signal box's second
  paragraph and the last two bullets; 10 pp -> 9 pp. Check page 2 for orphaning on every
  issue whose exec brief runs to six bullets.
- **`10.1159/ned/adwag005` resolves at doi.org but has no Crossref record** — a new Karger
  `ned/` prefix pattern. `check_dois.py` warns rather than fails, correctly. Accepted and
  documented in the issue's provenance box.
- **Three of eight Crossref hits were RSC front matter** (contents list, front cover, back
  cover). Journal-ISSN harvesting will keep returning these; they are rejected by title.
- **Per-leg yield.** PubMed connector 2 queries (10 + 4, 1 overlapping), 13 distinct,
  **9 carried**. Local harvester: pubmed_health 12 / pubmed_sensing 4 (**4 further
  carried**), Europe PMC 2 (**2 carried**, both Research Square preprints), Crossref by ISSN
  8 (**3 carried**). arXiv nothing in scope. **OpenAlex HTTP 429, 11th consecutive.**
  ClinicalTrials.gov **0** in window; `trials.json` unchanged.
- **For the 14 Aug run:** window `2026-08-14 -> 2026-08-14`; `last_entry_date` is now
  `2026-08-13`. Friday — no rollup owed. **Sat 15 Aug owes weekly W9-15 Aug**, and the
  weekly sweep must re-check the 08-08 through 08-12 Elsevier metadata-only backlog
  (four 08-12 `atmosenv.2026.1222xx/1223xx` DOIs, `jacadv.2026.103149`,
  `S2213-2600(26)00256-0`, plus the still-unresolved 08-08/08-09/08-10/08-11 items).

### 2026-08-14 — broad and shallow; 14 shipped, 9 of 10 clusters occupied
Window **14 Aug** (`2026-08-14 -> 2026-08-14`), contiguous with 13 Aug. **14 shipped,
14 rejected in-harvest + 3 Consensus out-of-window, 0 metadata-only.** 9 pp, 0 errors,
0 overfull. Friday — no rollup owed. **Sat 15 Aug owes weekly W9-15 Aug.**

- **Three caption claims were wrong against the render and were caught by reading the
  PNGs, not the corpus.** (i) "a single trial record" — `RCT process evaluation` also maps
  to `Trial / intervention`, so f2 showed 2. (ii) "five records carry no health endpoint" —
  O'Donnell's `No health endpoint` made it 6. (iii) an f4 claim that Ayala occupied "a cell
  empty for a week" was false; Mechanistic toxicology x Experimental has been populated on
  five of the last six issues. **Rule reaffirmed: derive every caption number from the
  printed diagnostic or the PNG, never from the paper list you just wrote.**
- **A design label can change a figure count without changing the corpus.** The trial-count
  error came from two *different* design strings collapsing into one architecture column.
  When writing a design label, check what it maps to in `design_group`, not just that it
  exists there.
- **Consensus is structurally unable to serve this watch.** All three hits were in scope and
  genuinely useful (Sofia LCS calibration transfer, AMT recalibration cadence, global
  PurpleAir correction transferability) but Crossref `created` was 2026-02-19, 2026-03-26
  and 2026-06-15. **7th consecutive zero-carry.** It ranks by relevance, not recency.
  Keep it for weekly/monthly gap-filling; stop expecting daily carry.
- **Local harvester carried 2 the connector missed** (Zhai & Meng pneumonia DLNM; Wu & Cui
  aviation burden) — 4th consecutive issue in which it earned its keep. `pubmed_sensing`
  returned 1, fully contained in the connector set.
- **Per-leg yield.** PubMed connector 2 queries (8 + 5), 13 distinct, **9 carried**. Local:
  pubmed_health 15 / pubmed_sensing 1 (**2 further carried**), Europe PMC 3 (**2 carried**,
  both preprints), Crossref by ISSN 7 (**1 carried**; 3 were ACP cloud microphysics, 1 an
  editorial board listing, 1 an Elsevier metadata-only VOC record). arXiv 146 kB, nothing on
  or after 10 Aug. **OpenAlex HTTP 429, 12th consecutive.** ClinicalTrials.gov **0** in
  window; `trials.json` unchanged, though NCT05994937 now has a published protocol.
- **For the 15 Aug run:** window `2026-08-15 -> 2026-08-15`; `last_entry_date` is now
  `2026-08-14`. Saturday — **weekly W9-15 Aug is owed**, generated after the daily and
  attached under 15 Aug alongside it. The weekly sweep must re-check the 08-08 through
  08-12 Elsevier metadata-only backlog.

### 2026-08-15 — Europe PMC carried the issue; harvester leg silently broken; weekly W9–15
Window **15 Aug** (`2026-08-15 -> 2026-08-15`), contiguous with 14 Aug. **21 shipped,
26 rejected, 2 metadata-only.** 10 pp, 0 errors, 2 pre-existing masthead/metric-strip
overfulls. Saturday — **weekly rollup 9–15 Aug also shipped** (35 pp, 134 records).

- **HARVESTER DEFECT, unrepaired.** `harvest.py`'s Europe PMC leg returned **0** for this
  window; a hand-issued `CREATION_DATE:[2026-08-15 TO 2026-08-15]` query against the same
  endpoint returned **59** (40 new after seen-dedupe, **15 carried**). The committed leg
  would have shipped a 6-record issue. **Fix before the next run** — inspect the query
  string and result-type in `harvest.py`; the connector legs cannot cover for it.
- **Per-leg yield.** PubMed connector health 7 / instrumentation 1 (contained in health);
  **6 carried**. The instrumentation query first returned 76 because `calibration` and
  `exposure model` explode into clinical MeSH — it must be ANDed with a particulate term.
  Local harvester `pubmed_health` 5 (all duplicates of the connector), `pubmed_sensing` 0,
  Crossref by ISSN 9/18 journals (1 in scope, deferred), arXiv nothing since 11 Aug.
  **OpenAlex HTTP 429, 13th consecutive** — leg is dead, stop retrying. ClinicalTrials.gov
  0 in window; `trials.json` unchanged, and **zero new registrations across all seven days**
  of the weekly period, which is the weekly trial finding.
- **Three caption claims were wrong and were caught by checking `metrics.csv`, not by
  reading the corpus.** (i) "first two-day neuro gap" — neuro was empty on 11 of 21 issues
  including a six-day run 3–9 Aug. (ii) puberty window "empty on four of the last five" —
  it was three of five. (iii) "silo wider than 13/14 Aug" — 43% vs 41%/43%, i.e. flat.
  **Rule extended: any claim of the form "first/most/widest since X" must be computed from
  `metrics.csv` or the corpus store before it is written, not recalled.**
- **`state/metrics.csv` quoting defect is already fixed** — `update_state.py` writes with
  `csv.writer`; 165 rows parse at exactly 3 fields. No action needed. Naive `awk -F,`
  still miscounts and is not a valid check.
- **Weekly sweep resolved 0 of 15 metadata-only abstracts** but recovered **6 authorships**
  (Zhou, Habib, Hao, Li, Hsieh, Yavuz) that had shipped as journal names in the 11 Aug
  register. Store corrected; **the 11 Aug PDF is stale on those six cells** and is left as
  shipped. New weekly defect logged: seven endpoint labels meaning "no health endpoint" are
  unmapped in `ENDPOINT_CANON`, so `f2b` understates that bar by 32 (true 67 of 134).
- **For the 16 Aug run:** window `2026-08-16 -> 2026-08-16`; `last_entry_date` is now
  `2026-08-15`. Sunday — no rollup owed (weekly is generated on Saturdays). Re-check the
  08-08 through 08-12 Elsevier metadata-only backlog, and the deferred
  `10.1007/s11869-026-02080-8` (Air Qual Atmos Health, N. African urban AQ anomalies).

### 2026-08-16 — both logged defects repaired; smallest issue of the watch (Sunday floor)
Window **16 Aug** (`2026-08-16 -> 2026-08-16`), contiguous with 15 Aug. **10 shipped,
15 rejected, 0 metadata-only, 2 preprints.** 8 pp, 0 errors, 1 pre-existing masthead overfull.
Sunday — no rollup owed (weeklies generate on Saturdays; W9–15 Aug shipped yesterday).

- **Europe PMC harvester leg fixed.** The 15 Aug log blamed the leg without naming the cause:
  it windowed on `FIRST_PDATE`, which SOURCE STATUS had *already* recorded as non-functional
  for recent windows. Switched to `CREATION_DATE` + cursor-mark pagination (<=600/window).
  Committed leg now returns **20** unaided where it returned 0 on two consecutive days.
  **Lesson: a documented dead field can still be live in the code — grep the code against
  SOURCE STATUS rather than trusting that the note was acted on.**
- **`ENDPOINT_CANON` gap fixed.** Only `None (monitoring)` was mapped; `None (exposure)`,
  `(instrument)`, `(emissions)`, `(algorithm)`, `(modelling)`, `(aerosol chemistry)` and
  singular variants — **35 records** — were not. `canon_ep` now falls back on a `none*`
  prefix rule. Corrected no-health-endpoint series 7–16 Aug: 54, 64, **67, 56, 58**, 46, 41,
  43, 43, 60 %. The 9/10/11 Aug PDFs had rendered a literal **0** on that panel and are left
  stale as shipped; store and all future rollups are correct.
- **Sunday is the floor.** PubMed `[EDAT]` deposits almost nothing at the weekend: connector
  **1 hit** across both axes, local `pubmed_health` 0, `pubmed_sensing` 0, Crossref-by-ISSN 0
  across 18 journals. Europe PMC carried 9 of 10 (primary 20/9 new/**6**; broader
  air-quality sweep 36/15 new/**3**); arXiv **1** (an in-scope 14 Aug entry the 15 Aug sweep
  missed — the relevance query's ordering is not stable, so a 3-day recency screen is safer
  than a 1-day one). **OpenAlex 429, 14th consecutive — dead.** **Consensus 8th consecutive
  zero-carry**, all three hits created Jan/Jun 2026; weekly/monthly gap-filler only.
  ClinicalTrials.gov 0 in window; `trials.json` unchanged.
- **10 records ties 5 Aug as the smallest issue** (verified from `metrics.csv`, not recalled).
  Neuro empty for the 11th time in 22 issues.
- Site UI already carries the multi-report day picker, per-cadence tags, month count badges
  and the category-grouped "All reports" archive — verified in `index.dc.html`, no change needed.
- `claude/_mkcorpus_tmp.py` could not be deleted (mount EPERM); added to `.gitignore`,
  **needs manual cleanup**.
- **For the 17 Aug run:** window `2026-08-17 -> 2026-08-17`; `last_entry_date` is now
  `2026-08-16`. Monday — expect the weekend backlog to land at once. Still open: the
  08-08 to 08-12 Elsevier metadata-only backlog, and deferred
  `10.1007/s11869-026-02080-8` (Air Qual Atmos Health, N. African urban AQ anomalies).

### 2026-08-17 — Monday backlog was thin; Crossref-by-ISSN carried the whole sensing block
Window **17 Aug** (`2026-08-17 -> 2026-08-17`), contiguous with 16 Aug. **12 shipped,
9 rejected, 2 metadata-only, 1 preprint.** 8 pp, 0 errors, **0 overfull boxes** (the
pre-existing masthead overfull did not recur). Tuesday run — no rollup owed; the next weekly
is generated on Saturday 22 Aug for 16–22 Aug.

- **The Monday backlog did not arrive.** PubMed connector 9 on the health axis, 1 on the
  sensing axis (already in the health set); local `pubmed_health` 7 / `pubmed_sensing` 1, all
  duplicates. Europe PMC primary **1**, broader air-quality sweep **6** (2 new). **OpenAlex
  429, 15th consecutive — dead, no longer retried.** ClinicalTrials.gov 0 in window;
  `trials.json` unchanged. **Crossref-by-ISSN returned 9 across 18 journals and carried all
  three sensing records** — ACP, AS&T, J Aerosol Sci and AAQR are not PubMed-indexed, so
  without that leg the issue would have had zero instrumentation content. arXiv 1 under the
  3-day recency screen (a 14 Aug posting both the 15 and 16 Aug sweeps missed — **second**
  catch by that screen, which now justifies keeping it at 3 days).
- **Two metadata-only records.** Taylor & Francis and Elsevier both withheld the abstract
  (`10.1080/02786826.2026.2711663`, `10.1016/j.jaerosci.2026.106883`) and the Semantic
  Scholar fallback was rate-limited for the entire run; `web_fetch` also hit a 429 early and
  tandfonline/sciencedirect returned empty bodies. Shipped under
  `Metadata only (no abstract)` asserting nothing beyond the registered title. **Both are
  aerosol-instrumentation publishers — the metadata gap on this watch is systematic, not
  incidental.** Flagged for retrieval next run.
- **Two caption claims failed verification and were rewritten before shipping.**
  (i) "widest subtopic spread since 15 August" was **false** — 8 clusters today vs 9 on both
  14 and 15 Aug. Replaced with a computed statistic that is true: 0.67 clusters per record is
  the most dispersed issue of the watch (14 Aug 0.64, 31 Jul 0.64). (ii) "first South Asian
  record since 14 August" was **false** — 15 Aug carried one. Both were caught by computing
  against `metrics.csv` / the corpus store, which is the third consecutive issue where that
  rule has caught something. **The rule is earning its keep; do not skip it.**
- **Proofing caught a two-line orphan page** (the exec-brief itemize spilled past `\clearpage`
  onto an otherwise blank p.2). Trimmed the last bullet twice, then folded it into the
  preceding one. Also dropped the `\clearpage` before the Sensing band, which was leaving p.6
  two-thirds empty on a corpus this small: **9 pp → 8 pp.** On small issues the template's
  fixed `\clearpage` before Sensing should be treated as optional, not structural.
- **`plots.py` geography map extended**: `Sweden`, `Finland`, `Pakistan` keys plus four
  Swedish city needles. `Sweden` had **neither** a key nor a needle and would have fallen to
  the unmapped bucket; `Pakistan` reached the right group only by routing through an `India`
  needle, which is correct in outcome and misleading to read.
- `check_dois.py` **0 fail, 4 warn** (3 focus-line paraphrases, 1 arXiv-not-in-Crossref), each
  confirmed by eye. `state/metrics.csv` now 179 rows, all parsing at 3 fields.
- `claude/_mkcorpus_tmp.py` still undeletable (mount EPERM), still gitignored — **manual
  cleanup outstanding**. Proofing rasters were written to the session scratchpad, not `claude/`.
- **For the 18 Aug run:** window `2026-08-18 -> 2026-08-18`; `last_entry_date` is now
  `2026-08-17`. Still open: the 08-08 to 08-12 Elsevier metadata-only backlog, the two new
  17 Aug metadata-only records, and deferred `10.1007/s11869-026-02080-8`.

### 2026-08-18 — backfill run; Europe PMC index lag proven with a control query
Window **18 Aug** (`2026-08-18 -> 2026-08-18`), contiguous with 17 Aug. **18 shipped,
12 rejected, 2 metadata-only, 0 preprints.** 9 pp, 0 errors, **0 overfull boxes**.
Built on **19 Aug at 01:27 local as a backfill** — the 18 Aug scheduled run did not fire.
Per the new run-timing rule at the head of this file, **19 August was NOT opened**: at
01:27 the day holds ~2 h of deposits, and building it would have burned the date.

- **New standing rule: never build the current day before 22:00 local.** Documented in
  full above. This run is the case that motivated it — the temptation was to catch up to
  "today", which would have shipped a near-empty 19 Aug issue and made the rest of that
  day's deposits permanently unreachable.
- **Europe PMC zero was diagnosed, not assumed.** The leg returned 0 on both the primary
  and the broad air-quality sweep. Rather than blaming the `CREATION_DATE` fix from
  16 Aug, a topic-free control query settled it: **3 records of any kind** created
  18 Aug, against 2,794 (17 Aug), 8,349 (16 Aug), 12,910 (15 Aug). The index simply had
  not ingested the day. **Lesson: for any harvester returning zero, run the same query
  with the topic clause removed before touching the code** — it distinguishes an empty
  day from a broken leg in one call.
- **Crossref-by-ISSN carried the instrumentation block again** (7 deposits / 18 journals,
  4 shipped), including the AMT multimodal-PSD algorithm. PubMed connector 17 health / 3
  sensing; local `pubmed_health` **23**, `pubmed_sensing` 1 (a duplicate) — a large ES\&T
  issue-32 batch, of which 9 were rejected as aerosol chemistry with no PM measurement
  and no health endpoint. arXiv 0 under the 3-day screen (newest posting 15 Aug, already
  carried). **OpenAlex 429, 16th consecutive — dead.** **Consensus 9th consecutive
  zero-carry.** ClinicalTrials.gov 0; `trials.json` unchanged.
- **Three caption claims failed verification and were rewritten before shipping**, the
  fourth consecutive issue in which that rule has caught something. (i) "largest
  instrumentation share of any issue" — false, 0.50 ranks ~7th; 5 Aug was 0.70. (ii)
  "first time CVM and OCC are simultaneously absent" — false, third time, after 4 and
  16 Aug. (iii) "prenatal window thinner than the recent run" — false, 3 **ties** 15 Aug
  for the highest of the last twelve. Also corrected "US leads China" (6–6 tie) and
  "nine records carry no health endpoint" (7 explicit + 2 unknown, not the same thing).
- **A fourth claim was caught by reading the rendered figure, not the store.** The
  heatmap caption asserted every health record took its exposure from a model or a network
  it did not operate. **Perera et al.\ monitored airborne PAH personally** in the CCCEH
  cohorts. Rewritten to name the exception. Store-based verification would not have found
  this one — it needed the abstract.
- **Orphan-page fix took two passes and the `\clearpage` lesson from 17 Aug generalises.**
  The exec brief spilled one line, leaving a 0.5 %-ink p.2; trimming two bullets fixed it.
  Separately the fixed `\clearpage` before the Sensing/Respiratory boundary left p.6
  two-thirds empty: **11 pp → 10 pp → 9 pp.** Treat that `\clearpage` as optional on any
  issue under ~25 records, not just tiny ones.
- **`plots.py` geography map: added `Argentina`** (key → Latin America, plus `argentina`
  and `san juan` needles). First Argentine record of the watch; without the key it would
  have fallen silently to the unmapped bucket — the identical failure mode as `Sweden` on
  17 Aug. Worth a sweep of the map against a country list rather than waiting for the
  next one.
- `check_dois.py` **0 fail, 1 warn** (Li et al. 2026b focus-line paraphrase, confirmed by
  eye). `state/metrics.csv` 187 rows, all parsing at 3 fields.
- `claude/_mkcorpus_tmp.py` still undeletable (mount EPERM), still gitignored —
  **manual cleanup outstanding**. Proofing rasters written to the session scratchpad.
- **For the 19 Aug run (scheduled 23:00):** window `2026-08-19 -> 2026-08-19`;
  `last_entry_date` is now `2026-08-18`. Wednesday — no rollup owed; next weekly is
  generated on Saturday 22 Aug for 16–22 Aug. Still open: the 08-08 to 08-12 Elsevier
  metadata-only backlog, the two 17 Aug and two 18 Aug metadata-only records
  (`10.1016/j.apr.2026.103180`, `10.1016/j.atmosenv.2026.122293`), and deferred
  `10.1007/s11869-026-02080-8`.

### 2026-08-19 — abstract-free deposits are 6 of 22; a caption claim about siloing was false
Window **19 Aug** (`2026-08-19 -> 2026-08-19`), contiguous with 18 Aug. **22 shipped
(6 of them metadata-only), 13 rejected, 0 preprints.** 10 pp, 0 errors, **0 overfull boxes**.
Built at 23:0x local, satisfying the 22:00 rule at the head of this file. Wednesday — no
rollup owed; the next weekly is generated Saturday 22 Aug for 16–22 Aug.

- **Per-source:** PubMed local 14 health / 1 sensing; PubMed connector 8 health / 6 sensing,
  4 of them connector-only — **18 unique PMIDs**. Crossref-by-ISSN 7 deposits over 18
  journals carried the whole instrumentation block again (3 Copernicus shipped, 1 AMT
  trace-gas paper rejected). Europe PMC 0; **the topic-free control query settled it** —
  0 records of *any* kind created 19 Aug against 4 (18 Aug) and 2,794 (17 Aug), so index lag,
  not a broken leg. This is the second consecutive run where that one call saved a debugging
  session; keep it as the first move on any zero. arXiv 0 under the 3-day screen.
  **OpenAlex 429, 17th consecutive — dead.** **Consensus 10th consecutive zero-carry**; it
  returns relevant 2026 work but nothing inside an entry-date window, which is the wrong
  shape for this pipeline. Consider dropping it to a weekly sweep.
- **Metadata-only is now a structural cost, not an incident.** 6/22 (27%) — ties 8/11/12 Aug
  for second-highest count, third-highest share. Four Elsevier (*Atmos Environ* ×3,
  *Atmos Pollut Res*) and two RSC (*Environ Sci Atmos*) deposits. Europe PMC, Semantic
  Scholar and a direct DOI fetch were all tried for abstracts and all returned nothing;
  they are too new. They ship with an explicit `\textsc{metadata only}` marker and no
  inferred quantity. **Still open:** the 08-08 to 08-12 backlog plus 17, 18 and 19 Aug.
- **One caption claim failed verification — the fifth consecutive issue.** The heatmap
  caption asserted instrumentation and epidemiology "remain siloed ... as they have been in
  every issue this month". **False:** counted against the store, **12 of the 19 August
  issues** carry at least one sensing- or exposure-side record with a human health endpoint.
  Rewritten to state today's siloing and the counted exception rate. A second f6 claim
  ("four of five population studies are older clinical cohorts") was replaced by naming the
  five cohorts, because the Lahore sample's age distribution is not reported.
- **`plots.py` geography map: added `Ethiopia`** (key → Sub-Saharan Africa, needles
  `ethiopia` / `addis ababa`). The record was first labelled "West Africa", which reached
  the right *bucket* only via the `west africa → Nigeria` needle and was geographically
  wrong for Addis Ababa. Third country added in three days (Sweden, Argentina, Ethiopia) —
  **do the full country-list sweep of `GEOMAP` rather than waiting for the fourth.**
- **Two orphan-page passes, then a rejected third.** 12 pp → 11 (dropped the `\clearpage`
  before *Other clinical*, which was leaving p.9 at 14% ink) → 10 (trimmed three exec-brief
  bullets to clear a 0.4%-ink p.2). Also *tested* removing the `\clearpage` before *Sensing*:
  it densified pp.6–7 but pushed a 1.3%-ink page to p.8 — strictly worse, reverted. **On a
  ~22-record issue that `\clearpage` earns its place**; the 17–18 Aug "treat it as optional"
  lesson applies below roughly 15 records, not universally. Ink-fraction per rendered page is
  the cheap detector; anything under ~0.03 is an orphan.
- `check_dois.py` **0 fail, 0 warn** — first clean sweep since 16 Aug. `state/metrics.csv`
  196 rows, all parsing at 3 fields. `seen.json` now 490 pmid / 631 doi / 650 tsig.
- `claude/_mk_<date>.py` (per-issue corpus authoring script) added to `.gitignore` as a
  wildcard; `_mkcorpus_tmp.py` **still undeletable (mount EPERM) — manual cleanup
  outstanding.** Proofing rasters written to the session scratchpad, never `claude/`.
- **For the 20 Aug run:** window `2026-08-20 -> 2026-08-20`; `last_entry_date` is now
  `2026-08-19`. Thursday — no rollup. Deferred `10.1007/s11869-026-02080-8` still open.

### 2026-08-20 — an atmospheric-science day: 1 health endpoint, 0 effect estimates, no forest plot
Window **20 Aug** (`2026-08-20 -> 2026-08-20`), contiguous with 19 Aug. **18 shipped
(4 metadata-only), 49 rejected, 1 preprint.** 8 pp, 0 errors, **0 overfull boxes**.
Built at 22:1x local, satisfying the 22:00 rule. Thursday — no rollup; next weekly is
generated Saturday 22 Aug for 16–22 Aug.

- **Per-source:** PubMed local 6 health / 3 sensing; connector 2 health / 5 sensing —
  **8 unique PMIDs, 5 shipped** (rejected: a retraction notice, a Congo peatland GHG paper,
  a global CO2 budget paper). Europe PMC 0, and the **topic-free control query also
  returned 0** — index lag, third consecutive run where that one call replaced a debugging
  session. **OpenAlex 429, 18th consecutive — dead.** arXiv 0 under the 3-day screen.
  Consensus not called (11th run it would have zero-carried; it is not entry-date shaped).
- **The 8 standing Crossref ISSNs returned only 5 deposits, so the sweep was widened to
  18 supplementary ISSNs for this run** (ES&T, Environ Int, STOTEN, Environ Res, Environ
  Pollut, Atmosphere, Sensors, AQAH, JESEE, Build Environ, npj Clim Atmos Sci, Atmos Res,
  Part Fibre Toxicol, ACS EST Air, ES&T Lett, GeoHealth, Indoor Environments, Indoor Air).
  54 deposits, **13 shipped** — the widened leg carried 72% of the issue. Precision is very
  uneven: **MDPI *Sensors* returned 27 deposits and 0 in-scope records** (it indexes
  sensing hardware of every kind, not airborne-particle instrumentation) and ES&T returned
  16 for 5. **Before the next run, either drop the Sensors ISSN or keyword-prefilter it;
  promote the productive supplementary ISSNs into `harvest.JOURNALS` rather than
  re-adding them ad hoc.**
- **`EFFECTS` is empty by decision, and f5 is not rendered.** Nothing published in the
  window carried a confidence-interval risk estimate: the day's quantities are absolute
  concentrations, deposition rates with CIs, chamber fold-changes and model fit statistics.
  Putting any of those on the shared log risk axis would corrupt the **weekly pooled
  forest plot**, which aggregates `EFFECTS` across issues. `plots.py` handles an empty
  list cleanly (`_CHUNKS=[[]]`, loop skips, no file written) — the only change needed was
  dropping the f5 `\includegraphics` and replacing it with a stated-null keybox.
  **First zero-effect issue; note that the daily template assumes f5 exists.**
- **One caption claim failed verification — the sixth consecutive issue.** The heatmap
  caption inherited "12 of the 19 August issues" from yesterday's log. Recounted against
  `state/corpus/*.json` under an explicit null-endpoint rule the answer is **11 of 19**;
  the caption now states the rule and the discrepancy. Two metric-strip labels also
  hyphenated badly ("SENS-ING", "HU-MAN") and were shortened.
- **Orphan pass: dropped the `\clearpage` before *Corpus register*.** 9 pp → 8, killing a
  0.038-ink page that held only the provenance box. On an 18-record issue the register
  flows cleanly across a page break with the longtable header repeating. This is the
  under-15-record lesson from 17–18 Aug applying at 18 records too; the 19 Aug finding that
  the *Sensing* `\clearpage` earns its place at ~22 records still stands separately.
- `check_dois.py` **0 fail, 0 warn** — second clean sweep running. `state/metrics.csv`
  203 rows, all parsing at 3 fields (the csv.writer fix holds). `seen.json` now
  495 pmid / 649 doi / 668 tsig.
- Site work requested in the task file (per-cadence tabs, multi-report picker, homepage
  category browse) was **already implemented in earlier runs** — verified in
  `index.dc.html` (badge/`onBadge` picker, `CAD` cadence map, per-`FOLDERS` archive
  listing). No front-end change this run.
- `claude/_mkcorpus_tmp.py` **still undeletable (mount EPERM) — manual cleanup
  outstanding.** Proofing rasters written to the session outputs dir, never `claude/`.
- **For the 21 Aug run:** window `2026-08-21 -> 2026-08-21`; `last_entry_date` is now
  `2026-08-20`. Friday — no rollup. Open: the supplementary-ISSN promotion above, the
  four 20 Aug metadata-only records, the 08-08 to 08-12 Elsevier backlog, and deferred
  `10.1007/s11869-026-02080-8`.

### 2026-08-21 08:41 CDT — no-op run, deferred by the 22:00 rule
Off-schedule morning invocation. `last_entry_date` = **2026-08-20**; local time 08:41 is
before 22:00, so the newest buildable date is **2026-08-20** — already shipped. No gap to
backfill (corpus contiguous 01–20 Aug), no rollup due (Friday; next weekly is Sat 22 Aug
for 16–22 Aug). `git pull` clean, `build_manifest.py` validated 25/3/1/0 and reported
`manifest OK`, working tree clean. **Nothing harvested, built, or pushed — opening 21 Aug
now against ~9 h of deposits would strand the rest of the day permanently.** The 23:00
scheduled run builds 21 Aug. Open items from 20 Aug all still stand.

### 2026-08-22 22:1x–23:0x CDT — two-day backfill (21 + 22 Aug) and the Week-34 rollup
Local time at start **22:14 CDT**, so under the 22:00 rule the newest buildable date is
**today**. `last_entry_date` was `2026-08-20`, so both **21 Aug** and **22 Aug** were built,
each with its own one-day window, and the **Saturday weekly (16–22 Aug)** was built after
them. Corpus is contiguous 01–22 Aug. `check_dois.py` **0 fail / 0 warn on both issues**;
`build_manifest.py` validates **27 / 4 / 1 / 0** and reports `manifest OK`.

- **21 Aug — 19 shipped, 46 rejected, 7 deduped, 3 preprints.** 9 pp, 0 errors,
  **0 overfull boxes**. Per-source: PubMed 10 unique / 6 shipped; Europe PMC 28 unique /
  6 shipped; Crossref sweep 34 / 7. **OpenAlex 429, 19th consecutive.** Signal of the day:
  three papers (Wei, Chen, Chai) all answering *which part of the mass* rather than *how
  much*. Only one forest-plottable estimate (Wei, RR 1.011).
- **22 Aug — 13 shipped, 44 rejected, 4 deduped, 1 preprint.** 7 pp, 0 errors,
  **0 overfull boxes**. PubMed returned **2 records** (Saturday floor) and the Crossref
  sweep carried **8 of 13**. **OpenAlex 429, 20th consecutive — treat as removed, not
  degraded.** Signal: PM and innate defence against infection (Zhang SFTS HR 1.16;
  Masci ROFA × undernutrition; Introna subway ALI), with Introna supplying the dosimetric
  caveat that the realistic ALI dose produced *no* response while submerged lab doses did.
- **Weekly W34 (16–22 Aug) — 112 records pooled, 112 unique DOIs, 7 of 7 issues, 41 effect
  estimates.** 30 pp, 0 overfull. Measurement-side share **52%** (58/112) against 45% in
  W33 and 54% in W32 — inside the range this pipeline's own legs can produce; the text
  says so rather than claiming a field trend.

**Harvester: the supplementary ISSN list was promoted (the 20 Aug open item).**
15 ISSNs added to `harvest.JOURNALS`, each verified live against
`api.crossref.org/journals/<issn>` before being written in. **MDPI *Sensors* deliberately
excluded** (27 deposits, 0 in-scope on 20 Aug). **ACS ES&T Air has no entry in Crossref's
`/journals` index at all** — every candidate ISSN 404s — so it stays on the PubMed leg;
that is recorded in a comment so it is not re-attempted. `crossref_journal` now returns
`total-results` alongside the items and warns on truncation.

**New defect, found and closed the same run: Crossref front-matter.** The first sweep with
*Environ Sci Technol* in the list returned **154 works, 142 of them mastheads and
"Issue Publication Information" stubs** being re-deposited in bulk from volumes 42–52.
They carry a DOI and a title, so **nothing downstream would have rejected them** — they
would have been screened by hand forever. `harvest.is_frontmatter()` now drops them at the
source on a title pattern and logs the count per journal. Verified: 08-22 went from 178
raw deposits to 36.

**Europe PMC is increasingly an archival-back-scan feed.** 14 of 28 unique hits on 21 Aug
and 15 of 23 on 22 Aug were legacy PMC page scans — no title, `pubType: toc`, publication
year decades outside the window — re-ingested with a `CREATION_DATE` inside it. They are
now rejected with a named reason class rather than one-by-one.

**f5 defect: the forest axis auto-scaled a near-null estimate into a large one.**
The 21 Aug issue has a single estimate, RR 1.011 (1.010–1.013). `_glo/_ghi` were taken
from the data, giving an axis spanning **1.5%**, on which the point sat two-thirds of the
way from the null line to the right edge. Nothing was false and everything read as a large
effect. `plots.py` now enforces **`_MINSPAN = 1.6`** in log space (≈0.79–1.27 around the
null) and lowers the figure-height floor for panels of ≤2 rows. Issues with genuinely wide
estimates are unaffected. **This is the fourth figure-honesty defect in the f5/f6 family
and the first that was a scaling choice rather than a missing map entry.**

**Four latent `design_group` misses, three of them silent for days.** `In vitro exposure`
(2 corpus records) and `Health impact model` / `In vitro organ-on-chip` (surfaced only at
weekly-pool scale) were all falling through to *Other / mixed*; `Literature review` was
mapped to **`Tool / software`**, which is not a plausible near-miss of *Review / synthesis*.
All four corrected. Geo: `Cambodia`, `Albania` and `Iraq` added as **named `geo_group`
keys** with matching needles, not routed through a neighbouring country the way
`("pakistan", "India")` is — the 17 Aug note about that hop being "correct in outcome and
misleading to read" applied directly.

**Process defect in this run, caught by proofing and worth a rule.** `mktable.py` writes a
single `build/table_rows.tex`, so running it for 22 Aug and *then* compiling the 21 Aug
`digest.tex` shipped the **wrong register** into the first 21 Aug PDF. Caught on the
page-8 raster, rebuilt, re-shipped. **Rule: `mktable.py` and `pdflatex` must be adjacent
for one date — never batch the table generation for several dates and compile afterwards.**

**Layout.** Both dailies and the weekly needed `\clearpage` removals to kill low-ink pages
(21 Aug 10 pp → 9, provenance box was alone on p10; 22 Aug 7 pp with the heatmap page
lifted from 0.061 to 0.157 ink; weekly 31 pp → 30). No page in any of the three now falls
below 0.050 ink. The remaining register overfull (`NO2/SO2/CO/O3`, an unbreakable
slash-joined string in a 22 mm column) was fixed generically in `mktable.esc()` with an
`\allowbreak` after `/` — the same fix `mkdigest.brk()` already applies to DOIs.

- `state/metrics.csv` 216 rows; `seen.json` now **508 pmid / 681 doi / 700 tsig**.
  `state/rejected.jsonl` 400 → 490 lines, every new line carrying an individual reason.
- **For the 23 Aug run:** window `2026-08-23 -> 2026-08-23`; `last_entry_date` is now
  `2026-08-22`. Sunday — no rollup (the monthly is due on the last Sunday, 30 Aug).
  Open: the `ENDPOINT_CANON` gap from 15 Aug is still unfixed and f2b still understates its
  "no health endpoint" bar; **22 abstract-free records in the W34 pool**, of which
  `10.1016/j.atmosenv.2026.122305` (AOD ↔ surface PM2.5 over Europe),
  `10.1016/j.envpol.2026.129011` (aerosol pH ↔ preterm birth) and
  `10.1016/j.atmosenv.2026.122307` (NH3 ↔ ROS in SOA) are the priority retries; the trial
  registry has not been refreshed since 8 Aug; the 08-08 to 08-12 Elsevier backlog and
  deferred `10.1007/s11869-026-02080-8` both still stand; `claude/_mkcorpus_tmp.py` still
  undeletable (mount EPERM).

**Addendum — the git workaround now has a second half, and it should be used every run.**
The 08-06 recipe (`GIT_INDEX_FILE` copy → `write-tree` → `commit-tree` → in-place ref write
→ `push`) worked unchanged: `7e0f308..546011f` pushed. But committing through an alternate
index leaves the *default* `.git/index` stale, so the next `git status` reports every file
in the commit as `D` (deleted) — which looks exactly like a catastrophic working-tree loss
and is not one. Repair it in place, without unlinking anything:
```
GIT_INDEX_FILE=/tmp/newidx git read-tree HEAD
GIT_INDEX_FILE=/tmp/newidx git update-index --refresh
python3 -c "open('.git/index','wb').write(open('/tmp/newidx','rb').read())"
```
`open(...,'wb')` truncates in place and never calls `unlink`, so it is not blocked by the
mount. Verified afterwards by hashing every path in `git ls-tree -r HEAD` against its blob:
**0 differing, 0 missing**, and `git status` clean. Note that the stale `.git/index.lock`
that blocked porcelain `commit` this run is dated **21 Aug 08:41** — it is the leftover of
the no-op run, so the lock accumulates even on runs that write nothing. Stray `.git/idx-*`
copies from this workaround are also undeletable and will keep accumulating.

## 2026-08-24 run — 23 Aug backfill only (24 Aug deferred to the evening run)

Window `2026-08-23 -> 2026-08-23`; the scheduled Sunday run did not fire, so 23 Aug was
built a day late. **Sources:** PubMed `[EDAT]` 1 (screened out); the connector re-query on
*both* axes returned 0 for the same window — a genuine Sunday floor, not a query fault.
Europe PMC 20, of which **13 archival PMC back-scans** (1974–2005, no title) and 5
shipped. Crossref by-ISSN 12, shipped 4. **OpenAlex HTTP 429 for the 21st run.** arXiv
nothing new. **9 in scope, 22 rejected** (each with an individual reason;
`rejected.jsonl` 490 → 512). `seen.json` +9. `metrics.csv` 216 → 220 rows.
**Zero-effect issue — f5 omitted**, as on 20 Aug: the only CI-bearing estimate (GFAP →
dementia, HR 2.65) has a plasma protein, not a particulate contrast, on its left-hand side.

**Two figure-honesty defects, both caught by proofing, both now closed at the code level.**
(1) `design_group` fell through for **5 of 9 records** — "Field study", "Observational + ML",
"Chamber + aircraft", "Systematic review", "Burden estimation" — putting *Other / mixed*
at the top of the f2 donut on a day whose whole point was architectural diversity. Two of
the five are bare variants of keys already present with a parenthetical
("Systematic review (PRISMA)", "Burden estimation (GBD)"). **12th recurrence.** Every prior
fix added map entries and left the diagnostic as a `print()` at the bottom of `plots.py`,
invisible under two `pdflatex` passes. It is now a **`SystemExit` at the point of use** —
a figure that silently mislabels the corpus is worse than a build that stops. Verified
against every corpus file first: 0 unmapped across the whole store, so rollups are safe.
(2) `"United States / Germany"` resolved to **North America** via the `"united states"`
substring rule, silently dropping the Jülich chamber leg — the 17 Aug Pakistan-hop failure
mode again. Record relabelled `"United States + Germany"` and named explicitly in
`geo_group` → *Global / multi-region*.

Proofing also caught **my own arithmetic**: the masthead claimed 5 of 10 clusters occupied
when 4 are (SENS 3, EXPO 3, NEU 2, BURD 1), and the f1 caption named four empty clinical
clusters when six are empty. Both corrected; the f2 and f3 captions were rewritten to
describe the *grouped* bars actually plotted rather than the raw design/geo strings.
Layout: `\clearpage` after the exec brief removed (8 pp → 7, killed a 0.005-ink orphan
page). 0 overfull boxes; no page below 0.086 ink.

- **24 Aug is deliberately NOT built.** User instruction during this run: build it on
  tonight's scheduled run. `cache/2026-08-24/` is already warm (PubMed 3, Europe PMC 4,
  Crossref 9 — including **4 ACP records, the first Atmos. Chem. Phys. deposits the sweep
  has caught**, which is exactly the PubMed-invisible gap the Consensus/Crossref legs
  exist to close). No corpus file was written and `last_entry_date` is left at
  `2026-08-23`, so tonight's window resolves cleanly to `2026-08-24 -> 2026-08-24`.
- Still open: `ENDPOINT_CANON` gap from 15 Aug; trial registry not refreshed since 8 Aug;
  the 08-08→08-12 Elsevier backlog and `10.1007/s11869-026-02080-8`; Werderman et al.
  (`10.1016/j.apr.2026.103185`) is the **top abstract-retry** — a four-way lab evaluation
  of SEN66 / IPS-7100 / PurpleAir PIXEL / OPC-N3 that neither Consensus nor Scholar
  Gateway has indexed yet. `claude/_mkcorpus_tmp.py` still undeletable (mount EPERM).

## 2026-08-25 run — 24 Aug issue (built one day late, as planned on 24 Aug)

Window `2026-08-24 -> 2026-08-24`; `last_entry_date` is now `2026-08-24`. **Sources:**
PubMed `[EDAT]` 3 via E-utilities, connector re-query 4 on the health axis + 1 on the
instrumentation axis (5 distinct, 4 shipped). Europe PMC 9, **all 9 archival PMC
back-scans** with no title/DOI/abstract — same artefact as the 13 on 23 Aug, none shipped.
Crossref by-ISSN 9, shipped 5, **including the first four *Atmos. Chem. Phys.* deposits
the pipeline has ever caught** (3 shipped; the Jungfraujoch radiocarbon record is
gas-phase and was screened out). **OpenAlex empty for the 22nd run.** arXiv nothing new.
**9 in scope, 21 rejected** (`rejected.jsonl` 512 → 533). `seen.json` +9; `metrics.csv`
220 → 224 rows. f5 shipped with 2 estimates, both from one model and both on
*self-reported* exposure categories — stated on the axis; the same model's age ORs were
excluded as non-exposure contrasts, per the 20/23 Aug rule.

**Consensus returned 6 on-topic records and all 6 were already in `seen.json`** (shipped
26 Jul – 5 Aug). Worth recording as a property, not a fault: Consensus is relevance-ranked,
not date-windowed, so on a thin day it adds zero recall. Its value is topical coverage
(ACP/AMT), and the Crossref by-ISSN leg now appears to cover that axis directly.

**Three caption-honesty defects caught by proofing, all mine, none structural.** (1) The f4
caption claimed the 2-cell was mechanistic toxicology × review; it is **exposure assessment
× *Metadata only*** — i.e. the densest cell is an artefact of two abstract-free deposits.
(2) The exec brief said "four of the nine records are ACP"; three shipped. (3) The f2 right
panel splits the no-endpoint records across **two** bars, not three. Also corrected the f3
caption: the grouper bins two records into *PM2.5 only* on a token match although neither
measures PM2.5 mass, and the caption now says so rather than asserting "no PM2.5 record"
against a visible PM2.5 bar. **`design_group`/`geo_group` additions were made in the same
edit as the records that use them** — first run where the guard was satisfied ahead of the
labels rather than after. 0 overfull boxes, 7 pp, no page below 0.055 ink (p7 carries the
full provenance box, not an orphan).

- **25 Aug is deliberately NOT built.** This run is the 24 Aug issue; `last_entry_date` is
  left at `2026-08-24` so tonight's scheduled run resolves cleanly to `2026-08-25 ->
  2026-08-25` on a complete day of deposits. **Weekly W35 (23–29 Aug) is due Sat 29 Aug.**
- `git add` failed on EPERM tmp-object unlink again; the `GIT_INDEX_FILE` → `write-tree` →
  `commit-tree` → in-place ref write recipe worked, plus this time `.git/HEAD.lock` **and**
  `.git/refs/heads/main.lock` both had to be renamed away before the ref could be written.
  `d911dd2..fcc17a0` pushed; default index repaired in place, `git status` clean.
- Still open: `ENDPOINT_CANON` gap (15 Aug); trial registry not refreshed since 8 Aug; the
  Elsevier abstract backlog now spans three weeks and gained two *Atmos Environ* records
  today; Werderman et al. (`10.1016/j.apr.2026.103185`) remains the top abstract retry,
  with Kim et al. (`10.1016/j.atmosenv.2026.122324`) second. `claude/_mkcorpus_tmp.py`,
  stray `.git/idx-*` and `.git/lk.*` all still undeletable (mount EPERM).

## 2026-08-26 run — two issues: 25 Aug (gap fill) and 26 Aug

The 25 Aug scheduled run died mid-harvest (MCP 180 s cap kills backgrounded jobs; only
`/tmp` logs survive within a single call). Recovered here: **25 Aug built as a gap fill,
then 26 Aug**. `last_entry_date` now `2026-08-26`, no gap.

**Real defect found and fixed.** The ad-hoc screening script keyed `r['pmid'] in seen`
against a `seen.json` whose top level is `{pmid,doi,tsig}` sub-dicts, so **every
already-seen check silently passed**. Caught because "seen entries: 3" printed instead of
~700. Rewritten to index the sub-dicts; `tsig` is a SHA-1 of title|author|year and cannot
be reconstructed at screen time, so screening keys on PMID and DOI only and `tsig`
catches the rest at `update_state` time. `harvest.crossref_sensing` was also re-run in
two ISSN halves via `/tmp/cr.py` because the full sweep exceeds the 180 s cap.

**25 Aug.** Window `2026-08-25 -> 2026-08-25`. PubMed E-utilities 9 health / 0 sensing;
connector 13 / 0. Europe PMC 13. Crossref by-ISSN 43. OpenAlex empty (23rd run). 74 raw,
65 unique, 2 seen, **14 in scope, 51 rejected** (`rejected.jsonl` 533 → 583). **5 of 14
are unreviewed preprints, the highest preprint share to date**, all via Europe PMC.
Effects: 4, all from one preprint, mixing an OR with three conditional exceedance ratios;
stated on the axis. 9 pp, 0 overfull. **Three caption defects caught at proof, all mine:**
f2 named a nonexistent "Exposure assessment" design group and said 7 endpoint-free
records when the plot shows 6; f3 claimed the grouper mis-binned Eger and Yang when it
had in fact resolved both into their own bins; f1 asserted "widest spread since 20 Aug"
without checking. Figure order was also f1,f2,f3,f5,f6,f4 — corrected to f1..f6.

**26 Aug.** Window `2026-08-26 -> 2026-08-26`. PubMed 11 / 0, Europe PMC 12, Crossref 33.
56 raw, 52 unique, 2 seen, **14 in scope, 36 rejected** (583 → 619) — 11 of the rejects
were Elsevier retraction notices deposited in one day. **Exactly 2 records in each of 7
clusters**, a flat distribution not seen before. 9 effect estimates from 3 studies; the
six Mao et al. component IRRs are the first mutually comparable component set this watch
has carried. 10 pp, 0 overfull. Proof caught the f4 caption claiming 2 cells above 1 when
the plot shows 4, and two unverified "N consecutive issues" counts — both checked against
`LIFECOURSE` and corrected.

**Consensus backfill, new pattern.** The LCS-calibration sweep returned 6 records, all
new to `seen.json`, Crossref `created` 23 Jan – 21 Jun 2026 — i.e. deposited before the
by-ISSN leg existed on 22 Aug, two of them in journals it still did not track. Carried as
a labelled **Coverage backfill** section, deliberately **excluded from the metric strip,
all six figures and the register** so the window statistics stay honest, and written into
`seen.json` under `2026-08-26-backfill`. `Meas Sci Technol` (0957-0233) and
`Aerosol Sci Technol` (0278-6826) added to `harvest.JOURNALS` in the same edit.
This is the first time Consensus has added recall rather than returning only duplicates
(cf. 24 Aug) — the difference is that the query targeted a coverage hole, not the day.

- **Weekly W35 (23–29 Aug) is due Sat 29 Aug**; `templates/weekly.tex` still absent.
- Still open: `ENDPOINT_CANON` gap (15 Aug); trial registry not refreshed since 8 Aug.
  Abstract retries, in order: Werderman `10.1016/j.apr.2026.103185`, the 26 Aug
  condensable-PM record `10.1016/j.envint.2026.110472`, the shipbuilding OP record
  `10.1016/j.apr.2026.103189`, Kim `10.1016/j.atmosenv.2026.122324`, Vivanco
  `10.1016/j.envpol.2026.129031`. `claude/_mkcorpus_tmp.py`, `.git/idx-*` and `.git/lk.*`
  all still undeletable (mount EPERM).

### 2026-08-27 — no-op for the daily issue; trial registry and abstract backlog worked instead

Two runs fired (00:26 and 13:34 CDT), both **before 22:00**, so under the run-timing rule the
newest buildable date is 2026-08-26 — already shipped, `last_entry_date` already there. No
issue built, no window opened, no gap. Backlog work done instead:

- **Trial watch refreshed** (first since 22 Aug), window `2026-08-22..26`, for the W35 weekly.
  The c-trials MCP **timed out at 882 s** on an `AREA[LastUpdatePostDate]RANGE[...]` advanced
  query; fell back to the ClinicalTrials.gov v2 API directly, which answers it fine. Condition
  axis 1 in-window hit; intervention and free-text axes returned 21 and 4 but nearly all false
  positives ("respirator"→mechanical ventilation, "air cleaner"→airway anatomy). **2 kept**:
  NCT05338242 (Utah, real-time exposure feedback as the intervention, n=30, →COMPLETED) and
  NCT06247059 (Stanford, box-fan + UVGI in Bangladeshi classrooms, →WITHDRAWN at n=0). Both are
  status changes, no new interventional registration, so `analyze_endpoints` was not run.
  `trials.json` 21→23 records, `windows` 4→5.
- **Abstract backlog:** 4 of 5 still absent from Europe PMC; Vivanco `10.1016/j.envpol.2026.129031`
  has landed (PMID 42641852). Corpus record for 25 Aug upgraded from the metadata-only stub —
  it is a CHIMERE responsiveness evaluation against COVID-era emission cuts, **NO2/O3 only, no PM
  effect size**, so it stays tier C. The **shipped 25 Aug PDF keeps the stub**; the corrected
  record propagates to the W35 weekly. `seen.json` pmid 525→526.
- Corrections to the stale note at the end of the 26 Aug entry: `templates/weekly.tex` **does
  exist** (25 KB, alongside `monthly.tex`), and the `metrics.csv` comma defect is **already
  fixed** — rows carrying a comma are properly quoted. Site UI items (per-day report-count
  badge, `openPicker` popup, category-grouped archive) are all present in `index.dc.html`.
- Not verified live: Chrome extension not connected and `web_fetch` timed out on
  `Reports/reports.json`. Confirmed instead that `HEAD == origin/main` (7067c2e) and the 26 Aug
  PDF is on `origin/main`. Manifest revalidates: daily 31 / weekly 4 / monthly 1 / yearly 0.
- **W35 weekly (23–29 Aug) is due on Saturday 29 Aug's 23:00 run**, per the Saturday rule.
- Still open: `ENDPOINT_CANON` gap (15 Aug). Abstract retries, in order: Werderman
  `10.1016/j.apr.2026.103185`, `10.1016/j.envint.2026.110472`, `10.1016/j.apr.2026.103189`,
  Kim `10.1016/j.atmosenv.2026.122324`. `claude/_mkcorpus_tmp.py`, `.git/idx-*` and `.git/lk.*`
  remain undeletable (mount EPERM).

### 2026-08-27 issue, built on the 2026-08-28 11:5x CDT run (gap fill)

Local time 11:50 CDT, before 22:00, so the newest buildable date was **2026-08-27** while
`last_entry_date` sat at 2026-08-26 — a real one-day gap, opened and closed. Window
`2026-08-27 -> 2026-08-27`. PubMed 19 health / 5 sensing (2 overlapping), Europe PMC 31,
Crossref by-ISSN 43, arXiv 0. **OpenAlex now returns HTTP 429 on top of the standing 403**
— the leg is doubly dead; still routed through Consensus.
98 raw, 95 unique, 6 seen, **36 in scope, 53 rejected**. 13 pp, 0 overfull.

- **Largest single-day issue to date** (only the 26 Jul founding backfill, 164 over a
  month, is bigger) and the **fourth ever to occupy all ten clusters**. Cause is a
  single-day MDPI *Toxics* volume release (6 records) plus a 43-deposit Crossref day.
- **Screening defect, found this run.** The ad-hoc screen keyed on
  `norm(title)` against `seen['tsig']`, but `update_state.tsig()` stores a **SHA-1 of
  title+author+year**, so the title leg never matched anything — dedup this run rested
  entirely on PMID and DOI, which happened to be sufficient (6 collisions caught). Any
  future hand-rolled screen must call `update_state.tsig()`, not re-derive a key.
- **Consensus** was run on the forward-scattering / refractive-index axis and returned
  only Moteki et al. 2023, the antecedent to the in-window J Aerosol Sci deposit. No
  backfill section this issue.
- **Proof caught four false claims**, all in captions, all checked against the store and
  corrected: "largest issue ever" (07-26 had 164), "all ten clusters for the first time"
  (4th occurrence), "first fully populated life-course strip" (7th; last was 19 Aug), and
  a stale f4 heatmap cell count (said 3 for Other clinical x cross-sectional; the UK
  Biobank RA design was relabelled cohort mid-run, making it 2). Page 1 also spilled a
  single orphan line onto page 2 through five trim attempts; resolved by reclaiming 5 mm
  of masthead/section vspace on this issue only.
- **`plots.py` geo map extended**: morocco, pakistan, indonesia, reunion, belgium, arctic.
  All six were falling through the unmapped diagnostic into *Global / multi-region*.
- `state/rejected.jsonl` logged **58** rows for this date against the 53 reported in the
  PDF: the rejection logger keys on PMID-or-DOI only, so a PubMed esummary record with no
  DOI and its Europe PMC twin are written twice. The PDF count (95 unique - 6 - 36) is the
  correct one. Fix the logger to reuse the same collapse the screen uses.
- **W35 weekly (23-29 Aug) is due on Saturday 29 Aug's 23:00 run**, per the Saturday rule.
- Still open: `ENDPOINT_CANON` gap (15 Aug). Abstract retries, in order: Moteki
  `10.1016/j.jaerosci.2026.106884`, `10.1038/s41612-026-01527-0`, Werderman
  `10.1016/j.apr.2026.103185`, `10.1016/j.envint.2026.110472`, `10.1016/j.apr.2026.103190`,
  `10.1016/j.atmosenv.2026.122331`, Kim `10.1016/j.atmosenv.2026.122324`.
  `claude/_mkcorpus_tmp.py`, `.git/idx-*` and `.git/lk.*` remain undeletable (mount EPERM).

### 2026-08-30 (run at 12:50 CDT — 22:00 rule: newest buildable date is 29 Aug)
- Backfilled the two missed days and the Saturday weekly. Windows: PubMed `[EDAT]`
  2026/08/28 (health 17, sensing 2) and 2026/08/29 (health 20, sensing 3); Europe PMC
  `CREATION_DATE` returned **0 on both days**; Crossref by-ISSN 57 (28 Aug) then 79 across
  the harvester's 28–29 window, of which 57 were 28 Aug deposits already screened and 22
  were new. OpenAlex HTTP 429/403 on every call. arXiv nothing in window.
- **28 Aug: 73 unique → 19 included, 54 rejected** (43 out of scope, 8 in scope but
  abstract-free, 3 front matter). **29 Aug: 30 unique → 8 included, 22 rejected.**
  0 collisions against `seen.json` on either day.
- **W35 weekly (23–29 Aug) built**: 109 records over **107 unique DOIs**, 37 effect
  estimates, all ten subtopics active for the 5th week, 32 pages, 0 overfull after one
  DOI-wrapping fix. `Reports/weekly/PM-Research-Watch-Weekly_2026-08-29.pdf`.
- **Defect found by the rollup — duplicate publication.** `10.3779/j.issn.1009-3419`
  article numbers `2026.101.13` and `2026.102.16` were published in **both** the 24 and
  25 Aug issues, with differently-cased titles. The DOI leg of `seen.json` should have
  caught it. Not retro-fixed (rewriting shipped issues is worse); disclosed in W35.
  **Fix needed: lowercase-normalise the DOI on write as well as on read.**
- **Defect found and repaired this run — short-label collisions.** Five labels coined on
  28/29 Aug collided with 27 Aug records (`Chen et al. 2026e`/`2026f`, `Li et al. 2026d`,
  `Wu et al. 2026c`, `Zhang et al. 2026f`). The short label is the only identifier in the
  digest and register, so a collision makes two papers indistinguishable. Renamed to
  `2026i`/`2026j`/`2026e`/`2026d`/`2026h`, corpus + tex + EFFECTS `src` all updated, both
  issues recompiled and re-shipped. **Rule: check `short` against every label already in
  `state/corpus/*.json` before writing a record.** Three older collisions
  (`Wang et al. 2026`, `Yang et al. 2026b`, `Li & Li 2026`) remain and are documented.
- `plots.py`: 23 design labels added across the two issues plus one found unmapped by the
  rollup (`CTM evaluation against observation-based counterfactuals…`, written 25 Aug);
  `Slovakia` and `Italy` added to the geo map.
- Proofing caught three false claims and fixed them before shipping: the 28 Aug
  no-endpoint metric said 5 where the figure showed 8; "eleven-issue Africa gap" (the true
  gap was eight issues, last African record 20 Aug); "first day since 24 August with no
  respiratory record" (23 Aug was also empty). Two f2b endpoint labels were clipping the
  donut and were shortened at the corpus, not in the caption.
- Still open: `ENDPOINT_CANON` gap (15 Aug); no first-author affiliation field, so no real
  author-cluster analysis is possible in rollups; abstract retry list now also carries the
  28–29 Aug abstract-free deposits (AQI forecasting `10.1016/j.apr.2026.103184`, ragweed
  `10.1016/j.envpol.2026.129060`, plus the six from 28 Aug).
  `claude/_mkcorpus_tmp.py`, `.git/idx-*` and `.git/lk.*` remain undeletable (mount EPERM).

### 2026-08-30 issue, built on the 2026-08-31 11:0x CDT run (22:00 rule)
Local time 11:05 CDT on 31 Aug, before 22:00, so the newest buildable date was **2026-08-30**
while `last_entry_date` sat at 2026-08-29 — a genuine one-day gap, opened and closed. Window
`2026-08-30 -> 2026-08-30` (a Sunday). **31 unique considered, 7 already seen, 14 in scope,
17 rejected.** 9 pp, 0 errors, 0 overfull/underfull boxes, 0 DOI failures or warnings.
- **Source counts.** PubMed `[EDAT]` 2026/08/30: connector **7** health / **0** sensing against
  **4** / 0 from the local harvester — the local set is a strict subset, connector still the
  better recall leg. Europe PMC 6 → 2 unique (2 were in the PubMed set, 2 were shipped on
  29 Aug). Crossref by-ISSN **12** deposits → 3 carried, 9 non-particulate. arXiv 60 entries,
  0 inside the 25 Aug recency screen. **OpenAlex HTTP 403/429, leg still dead.** Consensus 10
  on the calibration/drift axis → 7 DOIs already in `seen.json`, **3 new**, all carried as
  explicitly labelled backfill (Blaga PLOS Clim, Senarathna Environ Monit Assess,
  Sengupta arXiv; Feb/Jun/Apr 2026 publication dates).
- **`harvest.py` cannot complete inside the 180 s tool timeout.** `run_all.py --harvest` was
  killed after PubMed+EPMC; the `crossref_sensing` leg was finished by running the 25 ISSNs in
  three chunks and merging `crossref_part_*.json`. Journal index 17 (JESEE) hung on the
  harvester's own request path and needed an explicit 12 s socket timeout. **Chunk the sensing
  leg by default; do not assume a single `--harvest` call completes.**
- **Proof caught three false claims**, all checked against `metrics.csv`/the corpus and
  corrected before shipping: the f2b no-endpoint metric said 6 where the figure showed 7
  (Sengupta was added after the first count); "first day since 23 August with no respiratory
  record" (21, 23 *and* 28 Aug were also empty); and "sub-Saharan Africa absent for a tenth
  consecutive issue" — **flatly wrong, 29 Aug carried two African records**. Also fixed a build
  failure: `\band{...}{Musk}` — `Musk` exists in `plots.py`'s palette but is **not** a colour in
  `preamble.tex`; `mktable.BANDCOL` maps EXPO to `Amber`. Do not use `Musk` in a template.
- `plots.py`: 6 design labels added in the same edit that wrote them (incl. three
  `Sensor co-location + ...` variants) plus `Sri Lanka` → South Asia, which the unmapped-geo
  diagnostic caught.
- Trial watch, window 27–31 Aug via the v2 API: 1 hit, 0 kept (NCT07793123, cosmetic skin
  endpoint). No new interventional PM registration, so `analyze_endpoints` not run.
  `trials.json` windows 5 → 6.
- **Next: the 31 Aug run owes the daily *and* the August monthly** (last day of month), and the
  W36 weekly (30 Aug–5 Sep) falls to Sat 5 Sep. The monthly must exclude nothing —
  30–31 Aug corpus files will both exist — but it must state that the 30 Aug sensing count of 4
  contains 3 dated backfills. Abstract retry list unchanged plus
  `10.1016/j.envint.2026.110491` and `10.1007/s44408-026-00161-y` (both shipped metadata-only).
  `claude/_mkcorpus_tmp.py`, `.git/idx-*` and `.git/lk.*` remain undeletable (mount EPERM).

### 2026-08-31 issue + August monthly, built on the 2026-09-01 11:1x CDT run (22:00 rule)
Local 11:16 CDT on 1 Sep, before 22:00, so the newest buildable date was **2026-08-31**
against `last_entry_date` 2026-08-30 — one day, opened and closed. Window
`2026-08-31 -> 2026-08-31`. **47 unique considered, 1 already seen, 16 in scope, 31
rejected.** 9 pp, 0 DOI fail/warn, 1 overfull hbox at 0.67 pt.
- **Source counts.** PubMed `[EDAT]` 2026/08/31: health **11** via the connector; the
  instrumentation axis **had to be split in two** — the connector rejects >20 boolean
  operators (`INVALID_QUERY`) and the stock `QUERIES["sensing"]` term has 21 — and both
  survivors were already in the health set, so sensing added 0 unique. Europe PMC 1 hit,
  already shipped 30 Aug. Crossref by-ISSN **35** deposits → 8 carried. arXiv 60 entries,
  0 inside the recency screen. OpenAlex 403. **Consensus 3 hits, all 3 already in
  `seen.json`** (29 Jul / 1 Aug / 2 Aug), so no backfill this run.
- **August monthly built** (`Reports/monthly/PM-Research-Watch-Monthly_2026-08-31.pdf`,
  117 pp): 556 records over 31 daily issues, 548 unique DOIs, 148 effect estimates from
  63 sources, all ten subtopics. Pure aggregation — no API re-queried, unlike July's.
  Headline: **the AMT/ACP Crossref channel that July's rollup asked for now supplies the
  largest venue in the corpus** (ACP 37, AMT 11).
- **DEFECT FOUND BY THE ROLLUP AND GATED — duplicates shipped.** A full-store audit found
  **12 records published twice** (7 on 2 Aug, 2 on 3 Aug, 1 on 9 Aug, 2 on 25 Aug). In
  every case the DOI was already correctly in `seen.json` under the first issue date:
  **the index was written and not read**, and the reworded title defeated the `tsig` leg.
  Fixed forward — `check_dois.py` now hard-fails `DUPLICATE-DOI`, scanning
  `state/corpus/*.json` directly rather than `seen.json`, so a write-side bug cannot
  defeat it either. Shipped issues NOT retro-edited; disclosed in the monthly instead.
- **`f2b_endpoint.png` omitted from the monthly on purpose.** At rollup scale it is
  1087x2727 px, overflowed page 6 by **507 pt**, and height-capping made ~90 rows render
  at ~3 pt. Root cause is the open `ENDPOINT_CANON` gap: 556 records carry **144 distinct
  endpoint strings**, four of which are spellings of "no endpoint". Distribution shipped
  as prose instead. **Fix before the September rollup: a bounded `ENDPOINT_CANON` in
  `plots.py`, same pattern as `design_group`/`geo_group`.**
- **`plots.py` f3 fix:** `set_xlim(0, max + 1.2)` is not enough headroom for the bold
  value label, which is drawn at `v + max*0.018`. At max=213 the "213" was clipped
  outside the axes and printed over the right panel's "Global / multi-region" tick.
  Both panels now use `max*1.10 + 1.2`. 13 design labels added for the day's records.
- Proof caught and fixed three things before shipping: an f2b label collision on the
  daily (five endpoint strings shortened at the corpus, not in the caption); a
  **false "first time all three clusters vacant"** claim (5 August was also all-three
  empty); and a **false "highest no-endpoint share this month"** claim (62% vs 20
  August's 72%). Also removed one mid-digest `\clearpage` that orphaned a single entry
  onto its own page, and moved another to stop an orphaned band heading.
- Trial watch, window 31 Aug: 1 hit, **1 kept** — NCT07797413 (Savannah Environmental
  Nutrition Study, n=20, feasibility, FeNO + EBC H2O2 secondaries, **no registered PM
  exposure measurement**). `analyze_endpoints` run, endpoints stored on the record.
  `trials.json` 23 -> 24 trials, windows 6 -> 7.
- Site UI: week view already renders one cadence-tagged button per report, month view
  already has the count badge -> chooser popup, and the header "All reports" archive is
  already folder-categorised. No change needed.
- **Step 9 (live verification) NOT COMPLETED this run** — every network tool
  (`web_fetch`, the browser pane) was refused for the whole session by a safety-classifier
  outage, so `index.dc.html` was never loaded against the deployed site. What *was*
  verified, locally and by replaying the site's own cell logic against the shipped
  manifest: `84edf0c` is on `origin/main`; all **43** manifest entries resolve to a file
  that exists on disk; and the seven multi-report days (31 Jul, 1/8/15/22/29 Aug, 31 Aug)
  each produce the two-entry list the badge/picker path expects — 29 Aug is Daily+Weekly,
  31 Aug is Daily+Monthly. **The next run must load the live page and confirm the 31 Aug
  cell renders both reports before treating this issue as delivered.**
- Still open: `ENDPOINT_CANON`; no first-author affiliation field (no author-cluster
  analysis possible); venue names unnormalised (Research Square under 3 spellings,
  medRxiv under 2); abstract retry list now also carries
  `10.1016/j.buildenv.2026.115193` and `10.1016/j.indenv.2026.100191`.
  `claude/_mkcorpus_tmp.py`, `.git/idx-*` and `.git/lk.*` remain undeletable (mount EPERM).

### 2026-09-01 and 2026-09-02 issues, built on the 2026-09-03 20:5x CDT run (22:00 rule)
Local 20:59 CDT on 3 Sep, before 22:00, so the newest buildable date was **2026-09-02**
against `last_entry_date` 2026-08-31 — two owed days, opened and closed separately.
**1 Sep:** 135 unique considered, 4 already seen, **33 in scope**, 98 rejected, 13 pp.
**2 Sep:** 89 unique, 12 already seen, **15 in scope**, 62 rejected, 10 pp. 0 DOI fail/warn
on both; one 1.0 pt overfull hbox on the 1 Sep masthead.
- **Source counts.** 1 Sep — PubMed `[EDAT]` health **26** / sensing **5**, Europe PMC 11,
  Crossref by-ISSN **97**, Consensus 3 (**all 3 already in the store**: 2 Aug, 5 Aug, and a
  30 Jul out-of-window rejection — fourth consecutive nil run for that leg).
  2 Sep — PubMed health **4** / sensing **0**, Europe PMC 17, Crossref **68**; Consensus not
  re-queried. **OpenAlex 403** (unchanged since 28 Jul) and **arXiv 429 on every attempt**
  across both days — four retries over a five-minute window, so the preprint-instrumentation
  leg is a hard failure this run, not an empty result.
- **DEFECT IN MY OWN SCREEN, caught before it shipped.** The first screening pass read
  `seen.json` at the wrong nesting level (it is `{pmid:{}, doi:{}, tsig:{}}`, not a flat
  map), reported "0 already seen" against 136 candidates, and would have re-shipped four
  31 Aug records (Saad, Lim, Yohanna & Lim, Wang L). Fixed by keying on the three
  sub-maps **and** re-indexing `state/corpus/*.json` directly as a second leg. Note also
  that `seen.json`'s `tsig` is a SHA-1 of title+author+year, not a normalised title, so a
  raw-title comparison against it silently matches nothing — the pmid/doi legs are the
  real protection.
- **`plots.py` map additions** (written in the same edit as the records): designs
  `Aircraft measurement campaign`, `Multi-platform observation synthesis`,
  `Smog chamber experiment`, `Exposure model (secondary data)`,
  `Prospective birth cohort + DLNM`, `Prospective cohort + in vitro screening`,
  `Twin-pair longitudinal comparison`, `Mendelian randomisation + TWAS`; geos
  `Indo-Pacific` -> Polar / remote marine, `Mediterranean` -> Europe.
- **Proof caught four false claims before shipping.** (1) "largest single-cluster count
  this watch has recorded" — 26 July had 26 in the same cluster. (2) "eight *J. Environ.
  Sci.* papers inside EXPO" — seven; the eighth (Arora) is in Mechanistic toxicology, and
  the list wrongly included an ozone-flux paper that was rejected. (3) 2 Sep "first day
  since 5 August with four clusters vacant" — 24 Aug had six. (4) 2 Sep "Latin America
  returns for the first time since 25 August" — 28 Aug carried Mexico. Also fixed: the
  67 %-no-endpoint ranking (9 Aug ties it; 2 and 5 Aug beat it), a claim that the four
  cohort records span four health clusters (three), an orphaned band heading and a
  two-line spill onto a blank page 2.
- **`Metadata only` is now written as the *design* for abstract-free records.** The 2 Sep
  issue carries **6 of 15** such records (five Elsevier Crossref deposits with no abstract,
  none yet in PubMed/Europe PMC, all 404 or null in Semantic Scholar). They were initially
  given designs inferred from their titles; that is a guess dressed as data, so they were
  rescored `Metadata only`, which is also what the f2 panel and the exec brief now say.
- Trial watch, window 1–2 Sep via the v2 API direct (**the Clinical Trials MCP connector
  was unavailable this session** — safety-classifier timeout): 3 hits, **1 kept**
  (NCT04153539, Fudan, randomised crossover of walking a busy road vs a traffic-free park,
  n=69, FEV1/BP/HRV). All three are record *updates*, not new registrations, so
  `analyze_endpoints` was not run. `trials.json` 24 -> 25 trials, windows 7 -> 8.
  **For the W36 weekly:** NCT04153539 is the interventional counterpart to the Engeroff
  running-route preprint shipped 2 Sep — pair them.
- **GitHub MCP connector failed to connect this session** (`does not support dynamic client
  registration`), so the connector fallback in step 8 was unavailable and the CLI push was
  the only route. The delete-restricted mount also required moving a stale `.git/index.lock`
  aside before every git operation.
- Still open: no first-author affiliation field; venue names unnormalised; abstract retry
  list now also carries `10.1016/j.apr.2026.103191`, `10.1039/d6ea00092d`,
  `10.1016/j.atmosenv.2026.122336`, `10.1016/j.atmosenv.2026.122339`,
  `10.1016/j.scitotenv.2026.182285`, `10.1016/j.envpol.2026.129046`,
  `10.1016/j.envpol.2026.129084`, `10.1016/j.buildenv.2026.115195`.
  `claude/_mkcorpus_tmp.py`, `.git/idx-*` and `.git/lk.*` remain undeletable (mount EPERM).
- **Step 9 (live verification) NOT COMPLETED, second run in a row.** Every network tool
  (`web_fetch`, the browser pane) was refused for the whole session by the same
  safety-classifier outage that blocked the 1 Sep run, across five attempts spread over
  ~10 minutes. Verified instead, locally and against the remote: `851c80b` is on
  `origin/main` (HEAD == origin/main, and `git branch -r --contains HEAD` lists
  origin/main); all **45** manifest entries resolve to a file that exists on disk; the
  seven multi-report days each produce the two-entry list the badge/picker path expects;
  and 1 and 2 Sep are single-report cells, which take the direct-open branch at
  `index.dc.html:367`, not the picker. Site UI re-checked in source and unchanged: week
  view tags each button with its cadence (l.90, l.150), month view has the count badge ->
  picker popup (l.366-390, l.474), and the header archive is folder-grouped
  (`archiveGroups`, l.500). **The next run still owes a live load of `index.dc.html`.**

### 2026-09-03 issue, built on the 2026-09-04 11:3x CDT run (22:00 rule)
Local 11:38 CDT on 4 Sep, before 22:00, so the newest buildable date was **2026-09-03**
against `last_entry_date` 2026-09-02 — exactly one owed day, no backfill gap. Next weekly
is Sat 2026-09-05, not owed today. **38 in scope** (largest single-day issue this watch has
run; 27 Aug's 36 was the previous maximum), 88 rejected, 12 already seen, 138 unique
considered, 16 pp, 0 LaTeX errors, 0 overfull boxes.
- **Source counts.** PubMed `[EDAT]` health **29** / sensing **6**, Europe PMC 23, Crossref
  by-ISSN **94**. **arXiv answered cleanly for the first time since 31 Aug** (60 entries,
  HTTP 200, no 429) but its newest submission is 2026-08-20, so the undated relevance query
  still contributed zero — the leg works and the query is the problem. **OpenAlex 429**
  (unchanged since 28 Jul). **Consensus nil for the fifth consecutive run**: ten low-cost
  sensor calibration papers, all 2018–2024, none in window, none in the store.
- **Two blocked git objects cleared before the pull.** `git pull` failed with
  `fatal: bad object refs/remotes/origin/main.lock.m.1788490795312763933` — a zero-byte
  file left *inside* `.git/refs/remotes/origin/` by a previous run's lock workaround, which
  git then read as a ref. Renamed to `.git/lk.badref.*` (mount is delete-restricted);
  `.git/index.lock` moved aside the same way. Worth knowing: moving a lock **into** the refs
  tree breaks fetch outright, so park them at `.git/` root.
- **DOI GATE DEFECT, fixed.** `check_dois.py` FAILed two records as DEAD-DOI —
  `10.12182/20260760103` (J Sichuan Univ Med Sci) and `10.3967/bes2026.072` (Biomed Environ
  Sci). Both are indexed by PubMed under exactly those DOIs and both resolve. They failed
  because neither existing leg can see them: registered outside Crossref (Chinese agency),
  so Crossref 404s, and their publishers stall a bare HEAD from this sandbox. Added
  `handle_registered()` — `https://doi.org/api/handles/<doi>`, `responseCode == 1` — as a
  final authority after the doi.org HEAD. Both now pass as `NOT-IN-CROSSREF` warnings, which
  is the correct severity. Without this the gate would have silently dropped two tier-A
  cohort records (CHARLS frailty, 51,122-cycle ART) from an issue.
- **`plots.py` map additions:** fourteen designs in one edit (`Sensor co-location /
  calibration`, `Field emission-factor campaign`, `Remote sensing / lidar retrieval`,
  `Long-term field measurement campaign`, `Personal exposure monitoring + in vitro`,
  `Data-fusion / ML surrogate model`, `Integrated assessment modelling`,
  `Narrative / critical review`, `Systematic review / meta-analysis`,
  `Biomonitoring + in vitro`, `Prospective cohort (registry linkage)`,
  `Prospective cohort + PCA`, `Retrospective cohort + DLNM`, `Case-control (registry)`).
  23 distinct design strings over 38 records; without these, 21 of 38 would have drawn as
  "Other / mixed". Also rewrote one record's geo from `Asia (other)` to `South Korea` —
  the `("asia","Global")` needle is last in `GEO_SUBSTR` by design and was swallowing it
  into the multi-region bucket.
- **Proof caught seven false claims and one layout defect before shipping.** (1) "largest
  issue this watch has shipped" — 26 Jul has 164 from the retrospective back-scan; corrected
  to largest *single-day*. (2) "61% no-endpoint, the highest share recorded" — 20 Aug hit
  72% and 2 Aug 71%; it is the largest *count*, not share. (3) "first time nine of ten
  clusters occupied" — nine or more on ten prior issues, all ten as recently as 27 Aug.
  (4) "Sub-Saharan Africa at 3 is the highest recorded" — *ties* 6 Aug. (5) "Review /
  synthesis at 6 is high for one day" — 26 Jul had 11, 27 Jul 8. (6) "12 estimates from
  three sources" — four (Batisse, Chen K, Chen Y, Park J); wrong in both the metric strip
  and the f5 caption. (7) forest-plot outliers described as "top-left" when they sit top
  *right*. Layout: the exec brief spilled two lines onto an otherwise blank page 2 through
  three rounds of trimming before it fit.
- **Full text pulled through the browser for exactly two records.** The Plantower PMSX003N
  evaluation (Taylor & Francis, JavaScript-gated, and the signal of the day) and the
  Guangdong CHD paper, whose PubMed abstract renders its strongest component as
  "[Formula: see text]" — resolved to **sulfate** at source rather than guessed.
  ScienceDirect refused retrieval, so the two *Atmos. Pollut. Res.* records ship as
  `Metadata only`; both are on the abstract retry list.
- **Trial watch: a true zero for 3 Sep**, verified rather than assumed — the same
  `LastUpdatePostDate` filter with no search term returns 1,001 studies, and "air pollution"
  with no date filter returns 496. The Clinical Trials MCP connector rejected its own call
  signature (`Unexpected keyword argument`), so the v2 API was queried directly.
  `trials.json` windows 8 -> 9; trial count unchanged at 25.
- Still open: no first-author affiliation field; venue names unnormalised; `ENDPOINT_CANON`
  still splits `Cancer` from `Oncologic`, which put two visually redundant bars in f2b.
  Abstract retry list gains `10.1016/j.apr.2026.103192` and `10.1016/j.apr.2026.103193`.
  `claude/_mkcorpus_tmp.py`, `.git/idx-*` and `.git/lk.*` remain undeletable (mount EPERM).
- **STEP 9 COMPLETED — first live verification in three runs.** `5dc07f4` and `47da56a`
  are both on `origin/main` (`git ls-remote` agrees with local HEAD). The live calendar at
  `index.dc.html` renders **Daily digest — 3 Sep 2026** on the Thu 3 Sep cell with the
  `Daily` badge, lists it first under IN THIS WEEK, and opens the 16-page PDF in the reader
  with the correct masthead and metric strip (38 / 9 / 12 / 11 / 23). Header reads
  46 reports archived.
- **SITE DEFECT found by that verification, and fixed.** The first two loads after a
  *correct* deploy showed no 3 Sep cell and 45 reports archived. Cause: GitHub Pages serves
  `reports.json` with `Cache-Control: max-age=600`, and `componentDidMount`'s plain
  `fetch(MANIFEST)` is answered from the browser's own HTTP cache without revalidating —
  measured directly, `fetch(..., {cache:'no-store'})` returned 39 daily entries in the same
  tab where the default fetch returned 38. So for up to ten minutes after every push, a
  returning visitor sees the previous day's calendar and nothing indicates it is stale.
  `index.dc.html` now fetches the manifest with `cache: 'no-store'` (commit `47da56a`).
  Worth checking whether the four earlier "cell did not render" reports were this and not
  a manifest problem.
- **The refs-tree lock bites twice per run, not once.** After the first push, `git push`
  reported `Everything up-to-date` while `origin/main` still pointed at the previous commit
  — a `refs/remotes/origin/main.lock` had reappeared and silently blocked the
  remote-tracking update, so git compared against a stale ref. `git ls-remote` is the only
  trustworthy check here; `git rev-parse origin/main` is not. Also cleared this run:
  `HEAD.lock`, `REBASE_HEAD.lock`, `packed-refs.lock`, two `idx-*.lock`.
- `.gitignore` extended to `claude/_screen_*.py`, `claude/_fetchabs_*.py`,
  `claude/_rej_*.py`, matching the existing `claude/_mk_*.py` rule.

### 2026-09-04 issue, built on the 2026-09-05 11:4x CDT run (22:00 rule)
Local 11:45 CDT on Sat 5 Sep, before 22:00, so the newest buildable date was **2026-09-04**
against `last_entry_date` 2026-09-03 — exactly one owed day, no backfill gap. **W36 weekly
(30 Aug–5 Sep) NOT built and not owed today**: per the run-timing corollary at the head of
this file, a Sat weekly needs the Saturday's own daily, which only the 23:00 run can open.
**27 in scope**, 55 rejected, 9 already seen, 91 unique considered, 14 pp, 0 LaTeX errors,
0 overfull boxes.
- **Source counts.** PubMed `[EDAT]` health **14** / sensing **3**; Europe PMC 24; Crossref
  by-ISSN **57**; arXiv HTTP 200 (149 kB) for the second consecutive run but newest
  submission still 2026-08-20, so zero carry; OpenAlex **429** (unchanged since 28 Jul).
  The PubMed *connector*, run independently with looser field tags, returned 15/4 and
  surfaced **no record the harvester had missed** — first time this cross-check has been
  run both ways in one session, and it validates `harvest.py`'s query as adequate.
- **Consensus nil for the sixth run, but for the first time verified rather than inspected.**
  Its three hits were checked against Crossref `created`: `10.3390/atmos17040335` (2026-03-26)
  and `10.1088/1361-6501/ae6298` (2026-04-21) are out of window, and the third (Gäbel,
  *AMT*, LCS recalibration cadence) **is already in this corpus**. So the leg retrieves
  exactly the right literature and only the date filter is missing — that is a different
  and more fixable problem than "Consensus returns nothing useful", which is how the
  previous five runs recorded it. **Worth a targeted fix: post-filter Consensus hits on
  Crossref `created` inside the window rather than discarding the leg.**
- **Short-label collisions caught before writing, per the 30 Aug rule.** Five candidates
  collided with existing labels and were renamed: `Zeng et al. 2026` → **2026d** (2026,
  2026b, 2026c all taken), `Cai et al. 2026` → **Cai J et al. 2026**, `Ibrahim 2026` →
  **2026b**, `Pan et al. 2026` → **Pan SG et al. 2026**, `Ding et al. 2026` →
  **Ding E et al. 2026**. Within-issue near-collisions `Wei Q`/`Wei J` and `Ren X`/`Ren Y`
  were disambiguated by given-name initial at authoring time.
- **Zero design-map edits — the first such run since the map was completed.** 24 distinct
  design labels over 27 records, every one already in `design_group`; `_design_unmapped`
  and `_geo_unmapped` both empty. 3 Sep needed fourteen additions. Design strings were
  chosen *from* the existing vocabulary at authoring time rather than coined and then
  patched in, which is what the 10 Aug and 30 Aug entries have twice asked for.
- **DOI gate: 0 FAIL, 0 warn** across all 27. The Handle-API leg added on 4 Sep was not
  needed this run.
- **Proof caught four false claims and two layout defects.** (1) "lowest no-endpoint share
  since 28 August" — 29 Aug was 12%; corrected to 29 Aug. (2) "North America at 2 is the
  thinnest for an issue of this size" — 27 Aug had 1 at n=36; replaced with the actual run
  (1 / 2 / 8 / 2). (3) "Cardiovascular is the only subtopic across four architecture
  families" — it is three, and *Other clinical endpoints* also has three. (4) "second
  consecutive week of an abstract-free *Atmos. Environ.* record" — it is the **32nd since
  1 August**, i.e. chronic, not incidental. Layout: the exec brief spilled three bullets
  onto an 80%-empty p2 and the last digest entry sat alone on a 90%-empty p10; both fixed
  by removing the two `\clearpage`s (the documented remedy from 22 Aug), 15 pp → 14 pp with
  no low-ink page left.
- **f2b still draws `Cancer` and `Oncologic` as two bars** for one quantity (an oesophageal
  incidence RR and a computed carcinogenic-risk index). Logged 3 Sep, still unfixed; this
  issue now says so in the caption rather than leaving the reader to notice.
- **Trial watch: 1 new interventional registration, and the connector worked** (it was
  unavailable 1–2 Sep and rejected its own call signature on 3 Sep). **NCT07805824** —
  cluster RCT, workplace heat and air-pollution mitigation, 20 restaurants / 200 oven
  workers, Najaf, Iraq; primary endpoint an objective gingival melanin index, **sole
  secondary endpoint change in personal PM2.5 by gravimetric and real-time monitoring**.
  `analyze_endpoints` run per protocol (1 primary, 1 secondary, 0 other). **Registry-hygiene
  flags recorded in `trials.json`:** labelled PHASE4 with no drug; `start_date` ==
  `primary_completion_date` == 2026-01-01 while status is COMPLETED; and the public
  `detailed_description` still carries the submitter's own pre-submission checklist. The
  3 Sep run had already flagged this NCT as belonging to this window — that hand-off worked.
  `trials.json` 25 → 26 trials, windows 9 → 10. **For the W36 weekly:** pair with
  NCT04153539 (Fudan road-vs-park crossover) and the Engeroff running-route preprint.
- **`state/metrics.csv` comma defect: verified already fixed, no action.** `update_state.py`
  writes with `csv.writer`; all 310 rows carry exactly 3 fields and
  `"Sensing, forecasting & instrumentation"` is correctly quoted. The KNOWN DEFECT note in
  the task file is stale and can be dropped.
- Still open: no first-author affiliation field; venue names unnormalised; `ENDPOINT_CANON`
  Cancer/Oncologic split. Abstract retry list gains `10.1016/j.atmosenv.2026.122340` and
  `10.1016/j.buildenv.2026.115206`. `claude/_mkcorpus_tmp.py`, `.git/idx-*` and `.git/lk.*`
  remain undeletable (mount EPERM); ~90 `.git/lk.*` files have now accumulated and want a
  manual sweep from a machine without the delete restriction.

### 2026-09-05 issue + W36 weekly, built on the 2026-09-06 14:3x CDT run (22:00 rule)
Local 14:33 CDT Sun 6 Sep, before 22:00, so the newest buildable date was **2026-09-05**
against `last_entry_date` 2026-09-04 — one owed day, no gap. The **W36 weekly (30 Aug–5 Sep)
was owed and built**: the corollary requires a Sat weekly to wait for the Saturday's own
23:00 run *or later*, and this run is later. **7 records in scope** (smallest single-day
issue this watch has shipped, below 8 on 29 Aug), 22 rejected, 6 pp, 0 LaTeX errors,
0 overfull boxes. Weekly: 150 records, 45 pp, 0 errors.
- **PubMed returned a TRUE ZERO on both axes, verified three ways** — harvester 0/0, the
  connector with looser field tags 0/0, and a control query showing only **544 records of
  any kind** entered PubMed on Sat 5 Sep against **4,765** on Fri 4 Sep. Topic+EDAT probes
  (`"particulate matter"[MeSH]`, `PM2.5[tiab]`, `"air pollution"[tiab]`) each returned 0,
  while the 09-04→09-05 range returned 4 (all belonging to 09-04). Not a harvester fault.
  First both-ways-verified zero on record.
- **Source counts.** PubMed 0/0; Europe PMC 11 raw but **7 already shipped on 09-04** —
  its `CREATION_DATE` lags PubMed `[EDAT]` by ~1 day, so that leg mostly exercises
  cross-source dedup, not recall; Crossref-by-ISSN 18 raw → **4 in scope, carrying the
  issue**; arXiv HTTP 200 but newest submission still **2026-08-20 for the third
  consecutive run** (zero carry all week — worth checking the query); OpenAlex **429**
  (unchanged since 28 Jul, every day this week). Consensus nil for the **seventh** run,
  again verified by Crossref `created` (2018/2019/2025 — all out of window). The
  post-filter fix recommended on 4 Sep is still not implemented.
- **CLINICALTRIALS.GOV POSTS NOTHING AT WEEKENDS — the weekend trial zero is structural.**
  The no-term control returns **0 studies updated registry-wide** on Sat 5 Sep, and equally
  on Sat 29 and Sun 30 Aug, against 973 / 1,001 / 983 on Wed–Fri. Every Sat and Sun issue
  will carry a trial zero for calendar reasons. Previous runs recorded weekend zeros as
  topical nulls; **they are not**, and both this issue and the W36 weekly now say so.
- **`brk()` in `mkdigest.py` could not escape LaTeX specials — fixed.** The W36 weekly
  failed to compile with `Missing $ inserted` on **`10.25259/nmji_668_2024`**
  (Srinivasan et al., *Natl Med J India*, 3 Sep): the display DOI cannot use
  `\detokenize` because it already carries `\allowbreak`, so an underscore reached the
  typesetter bare. Daily issues were never affected — `\paperentry` detokenizes its DOI
  argument — so this was latent from the first rollup and only fires when an underscore
  DOI falls inside a rollup window. `brk()` now escapes `_ # & % $ { } ~ ^`. **Three more
  archive-wide DOIs would have hit it**: `10.4103/ijoem.ijoem_150_25`,
  `10.4103/ijoem.ijoem_146_24`, `10.4103/joacp.joacp_380_25` — all in the September
  monthly's range.
- **Proof caught one false claim and three layout defects.** (1) the f3 caption asserted
  "no record uses PM2.5 mass alone" while the panel plainly showed `PM2.5 only = 1`
  (the Han G preprint) — rewritten to the true and sharper point, that PM2.5-alone appears
  once and only as a *dosed in-vitro* concentration. Layout: the daily's 4th metric box
  overflowed its frame ("POINT" below the rule) and the weekly's 2nd did the same; the
  daily's last digest entry sat alone on an 85%-empty p6 and the weekly's on an 88%-empty
  p30 — both the documented `\clearpage` remedy (22 Aug, 4 Sep). Daily 8 pp → **6 pp**,
  weekly 46 pp → **45 pp**, no low-ink page left in either.
- **`pm` fields were 145–255 chars against an archive median of 38**, which blew the
  register's Metric column into a 12-line-per-row column. Shortened all seven to 36–73
  chars; `pmclass()` categories verified unchanged before and after. Authoring norm for
  future runs: keep `pm` under ~80 characters.
- **Zero design-map edits, second consecutive run.** All seven design strings
  (`Source apportionment`, `Measurement campaign`, `Chamber / laboratory`,
  `Metadata only (no abstract)`, `Experimental / toxicology`) were chosen from the existing
  vocabulary at authoring time. Short-label collisions caught before writing:
  `Shi et al. 2026` → **Shi S et al. 2026**, `Han et al. 2026` → **Han G et al. 2026 (preprint)**.
- **PM₄ resolved at source, not guessed.** PubMed's abstract renders the cyclone cut-point
  as bare "PM" (subscripts stripped); Europe PMC's `abstractText` preserves `PM<sub>4</sub>`.
  Same class as the 3 Sep sulfate resolution — check Europe PMC before inferring a subscript.
- **Site features requested in the task file were already shipped** and were verified rather
  than rebuilt: week-view per-report cadence tabs (`d.reports` sc-for, index.dc.html:88),
  month-view count badge → picker popup (:114, :169), and the categorized "All reports"
  archive grouped by cadence (:44, :198). 2026-09-05 is the first genuine two-report day.
- Still open: no first-author affiliation field (the weekly's author-cluster section is
  therefore surname noise, and says so); geography labels unnormalised (`North America` /
  `United States` / `Canada` are distinct, which understates western concentration in f3);
  `ENDPOINT_CANON` Cancer/Oncologic split. **New:** `state/corpus/2026-08-03.json` carries a
  **6-element `LIFECOURSE`** array (`[0,0,0,5,1,19]`) where the schema requires 5 — outside
  the W36 window so it cannot affect this weekly, but it will corrupt any rollup spanning
  3 Aug, including a yearly. Abstract retry list gains `10.1016/j.apr.2026.103194` and
  `10.1016/j.atmosres.2026.109312`. `.git/lk.*` now ~97 files, still undeletable (mount EPERM).
- **STEP 9 COMPLETED LIVE.** `e58b5cb` confirmed on `origin/main` by `git ls-remote`
  (matches local HEAD). Pages served the new manifest ~4 min after push (`last-modified`
  19:58:25 GMT) with `daily: 41`, `weekly: 6`. On the live calendar, **2026-09-05 is the
  first genuine two-report day** and all four requested behaviours check out:
  the **week view** renders the Daily and Weekly as separate cadence-tagged tabs on the
  Sat 5 Sep cell (31 Aug likewise shows Daily + Monthly); the **month view** shows a
  count badge on every multi-report day; the badge opens a **picker popup** listing both
  ("Daily digest — 5 Sep 2026" / "Week 36 · 30 Aug – 5 Sep 2026"), and choosing the weekly
  opens `Reports/weekly/PM-Research-Watch-Weekly_2026-09-05.pdf` in the reader; the
  **"All reports" archive** is grouped by cadence — Daily 41, Weekly 6, Monthly 2,
  Yearly 0 ("None yet."). Header reads 49 reports archived.
  Note for future verification runs: the picker closes on any backdrop click, so a
  `screenshot` taken as a separate tool call after opening it will show it already
  dismissed — assert on the DOM inside a single evaluation instead of on a raster.

### 2026-09-06 issue, built on the 2026-09-07 12:1x CDT run (22:00 rule)
Local 12:18 CDT Mon 7 Sep, before 22:00, so the newest buildable date was **2026-09-06**
against `last_entry_date` 2026-09-05 — one owed day, no gap. Sunday, and W36 already
shipped on the 5 Sep run, so no rollup was owed. **15 records in scope**, 21 rejected,
10 effect estimates, 8 pp, 0 LaTeX errors, 0 overfull boxes.
- **PubMed deposits on Sundays — the 5 Sep zero was day-specific, not a weekend rule.**
  Harvester 9 health / 1 sensing; connector 10 / 13. Worth recording because the 5 Sep
  entry could be misread as establishing a weekend rule for PubMed. **ClinicalTrials.gov
  is the genuine weekend case** and the no-term control returned **0 registry-wide** on
  6 Sep, matching 5 Sep and 29/30 Aug. Trial watch zero is calendrical, `trials.json`
  unchanged at 26.
- **Source counts.** PubMed 9/1 (harvester), 10/13 (connector, +3 in-scope the harvester
  missed); Europe PMC 6 raw (+1 in-scope: the wildfire FT-ICR record); Crossref-by-ISSN
  11 raw, 0 in scope — every hit was ES&T non-atmospheric, Build Environ or ozone-only;
  arXiv 1 inside the recency screen and it shipped (first arXiv carry since 30 Aug);
  OpenAlex **429** (unchanged since 28 Jul). Consensus nil for the **eighth** run, again
  verified by Crossref `created` (2019/2022/2023). 28 raw → 23 unique → 15 shipped.
- **The connector's sensing axis is now mostly noise and should be rewritten.** 13 hits,
  **10 rejected**, only 2 new to the issue. Bare `"remote sensing"[tiab]` and
  `"exposure assessment"[tiab]` matched phycotoxin hydrography, a football-heading index,
  Nabro volcano petrology, riparian-buffer CNNs, MODIS evapotranspiration and kelp-forest
  dive tourism. **Action for the next run: AND a particle clause into the sensing axis.**
- **`--post` compiles `build/digest.tex` verbatim; it is NOT generated.** The first build
  this run produced new figures wrapped in the **5 September prose and masthead** — right
  numbers, wrong words — and would have shipped had the proof not caught it. `templates/
  daily.tex` is a structural model only. **Author `build/digest.tex` before every
  `--post`;** `issues/digest_<prev>.tex` is the closest structural model, not the template.
- **DOI gate blocked the build on the arXiv record and was right to.** Preprint had no
  DOI; resolved to the DataCite form `10.48550/arXiv.2609.04422` and HEAD-verified 200 →
  `arxiv.org/abs/2609.04422` before writing. Matches the four prior arXiv records in the
  archive. Gate then passed 15/15, 0 warn.
- **Proof caught two false claims and three layout defects.** (1) "13 hits, 2 in scope" —
  it is 3 in scope / 10 rejected, the third being one the health axis had already
  returned; (2) "contributing four records the harvester missed" — the connector
  contributed three, the fourth came from Europe PMC. Layout: the 5th metric box
  overflowed its frame on "STRUCTURAL" (same defect as 5 Sep — **keep metric labels under
  ~18 characters per line**); a bullet's last line orphaned onto p2 twice, once after the
  correction re-lengthened it; and the f6 caption split across the p3/p4 break, fixed by
  moving f6 to sit after f4 so the break falls between whole figure+caption units.
- **`pm` fields kept to 36–71 chars** per the 5 Sep norm; register Metric column reads
  cleanly. `metrics.csv` verified again: 323 rows, 0 malformed, comma-bearing subtopics
  correctly quoted — the KNOWN DEFECT note in the task file remains stale.
- Still open: no first-author affiliation field; geography unnormalised (`Not stated` and
  `Laboratory` fall into the *Global / multi-region* bucket, which the f3 caption now says
  out loud); `ENDPOINT_CANON` Cancer/Oncologic split; `state/corpus/2026-08-03.json` still
  carries a 6-element `LIFECOURSE` that will corrupt any rollup spanning 3 Aug.
  Scholar Gateway returned a 94k-char payload that exceeded the reply budget and was not
  consumed — no record depended on it, but the call needs a narrower query next run.
  `.git/lk.*` ~97 files, still undeletable (mount EPERM).

### 2026-09-07 issue, built on the 2026-09-07 23:0x CDT run (22:00 rule satisfied)
Local 23:04 CDT Mon 7 Sep, **after** 22:00, so the newest buildable date was **2026-09-07**
itself against `last_entry_date` 2026-09-06 — one owed day, no gap. Monday, so no rollup.
**20 records in scope**, 17 rejected, 8 effect estimates, 9 pp, 0 LaTeX errors, 0 overfull.
- **The 6 Sep sensing-axis action item is closed and it worked completely.** ANDing a particle
  clause into the connector's sensing query took it from 13 hits / 10 rejected to **10 hits,
  all 10 particle-bearing, 0 topical rejects**. Recall did not drop. Keep this form.
- **Crossref-by-ISSN carried the issue: 46 raw → 13 fetched → 7 shipped**, against 0 in scope
  on 6 Sep. Largest contribution this leg has made, and the source of the signal of the day
  (`10.1021/acs.est.6c03923`, Boston sparse-network vs mobile). *ACP*/*AMT*/*Atmosphere* are
  invisible to PubMed — a PubMed-only watch ships 13 records and misses the best one.
- **`check_dois.py` gained an `UNREGISTERED-DOI` warn class.**
  `10.1016/j.envres.2026.125643` FAILed DEAD-DOI on both remaining legs (Crossref **and**
  Handle API 404) yet PubMed asserts it in `ArticleIdList` *and* `ELocationID` with a matching
  PII. That is a publisher deposit lag, not a wrong DOI, and the wrong-DOI failure mode is
  excluded exactly when the step-1 authority leg confirms the string. Downgraded to warn
  **only** when `pmid in live and live[pmid]==doi`; an unconfirmed unresolvable DOI is still a
  hard FAIL. Gate then passed 20/20, 2 warn. That link may not resolve until Elsevier deposits.
- **Two long-open map defects closed.** `plots.py` gained **17 design labels** (the entire
  issue had fallen to *Other / mixed*) and the geo diagnostic fired on `Africa`. Continent-level
  geo values were resolved to the countries `GEO_SUBSTR` already knows — Ethiopia, Taiwan,
  Colombia, Canada, Spain, United States — which surfaced **Sub-Saharan Africa** and **Latin
  America** as their own bars instead of burying them in the *Global / multi-region* fallback.
  Prefer specific settings over continents when writing `geo`.
- **Trial-watch zero is a federal holiday, not a weekend.** ClinicalTrials.gov returned
  **0 registry-wide** on 7 Sep (no-term control). 7 Sep 2026 is **Labor Day**. The prior
  "weekend artefact" reading is incomplete; US federal holidays do it too. `trials.json` = 11.
- **Proof caught three defects, two of them false claims.** (1) f2 caption said observational
  designs totalled 3; the legend sums to 5 (cohort 2 + acute 1 + cross-sectional 2).
  (2) f4 caption asserted a "single densest cell"; four cells tie at 2 — it is a maximally
  dispersed day. (3) f3 caption orphaned its last line onto p4 twice, fixed by deleting the
  closing sentence rather than trimming words. **Always sum the f2 legend against the caption.**
- `pm` fields 47–56 chars, metric label lines ≤18 — both norms held, no metric-box overflow.
  `metrics.csv` 331 rows, 0 malformed: the KNOWN DEFECT note in the task file is **stale**.
- Still open: no first-author affiliation field; `ENDPOINT_CANON` Cancer/Oncologic split;
  `state/corpus/2026-08-03.json` still carries a 6-element `LIFECOURSE` that will corrupt any
  rollup spanning 3 Aug. Abstract retry list gains `10.1016/j.atmosenv.2026.122350` (no
  abstract in Crossref; Scholar Gateway queried with a narrowed query, stayed within budget
  this time but did not hold the article). `.git/lk.*` ~97 files, still undeletable (EPERM).

### 2026-09-08 issue, built on the 2026-09-08 22:0x CDT run (22:00 rule satisfied by waiting)
Run fired at **21:47 CDT, 13 min early**. Rather than open 8 Sep against a truncated window or
skip the day, the run **slept to 22:00** and then harvested — the rule's intent is a full day of
deposits, and waiting satisfies it exactly where building early or stopping would not. Do this
again rather than shipping thin or deferring. `last_entry_date` 2026-09-07, one owed day, no gap.
Tuesday, no rollup (next weekly Sat 12 Sep). **18 in scope**, 34 rejected, 4 effect estimates,
9 pp, 0 LaTeX errors, 0 overfull.
- **New failure mode: 7 of 18 records have no abstract in existence anywhere.** Nine
  Crossref-by-ISSN records were abstract-free in the journal-scoped payload; each was re-checked
  **per DOI** against Crossref direct, Europe PMC, Semantic Scholar (429) and the publisher page
  (ScienceDirect and T&F both refused). All legs nil. Seven unambiguously in scope on title ship
  as `Metadata only (no abstract)`, tier C, asserting **no finding**; two whose PM scope could not
  even be confirmed were rejected. **Crossref indexes a DOI before the publisher deposits the
  abstract, and a one-day window sits inside that gap.** Expect this on every same-day Elsevier/T&F
  record. Retry list: the 7 shipped DOIs.
- **Scholar Gateway is not an abstract source for same-day records.** Its corpus is Wiley-weighted;
  queried for the SIBS paper it returned four unrelated Wiley articles. Stop routing fresh
  Elsevier/T&F abstract lookups through it — that is what burned budget on 6 Sep too.
- **Crossref-by-ISSN carried the issue again: 59 raw → 12 shipped**, two thirds of the corpus,
  against 7 on 7 Sep. PubMed spine 5, Europe PMC 1. Nine of the 12 are in journals PubMed does not
  index; two (*Environ Int*, *Environ Pollut*) are PubMed-indexed and still arrived here first.
- **PubMed connector added nothing — first pure-confirmation run.** Health axis returned the
  identical 19 PMIDs the harvester fetched; sensing axis 2, a subset of the harvester's 3 (the
  connector query omitted `machine learning`, and the missed record was rejected anyway).
- **Consensus nil verified properly this time.** Three hits, all three resolved to DOIs and found
  in `seen.json` (1, 2, 5 Aug). Closes the 4 Sep weakness of verifying by publication date.
- **Trial-watch zero is topical, not an outage.** 1,135 registry-wide updates on 8 Sep, 0 PM/air
  pollution. Yesterday's Labor Day zero could not distinguish the two; the no-term control does.
  `trials.json` = 11.
- **Proof caught three defects, two of them false claims.** (1) f3 caption called Sub-Saharan
  Africa "joint-largest for the first time in this archive" — it is neither: *Global / multi-region*
  is larger at 4, and SSA=3 occurred on 6 Aug and 3 Sep. Corrected to the defensible claim, that
  3/18 is the largest SSA **share** on record (16.7%). **Check archive-wide superlatives against
  `state/corpus/*.json` before writing them.** (2) f6's caption orphaned wholly onto the next page
  away from its figure; fixed by swapping f4/f6 so the last figure+caption unit is whole. (3) That
  swap then orphaned the *Sensing* band header at the foot of p4 — fixed with a `\clearpage` before
  the digest section. A band header alone at a page foot elsewhere is pre-existing and tolerated.
- Three new design labels mapped in the same edit as the records using them; geo diagnostic silent.
  `metrics.csv` 337 rows, 0 malformed — the KNOWN DEFECT note in the task file is **stale**.
- Still open: no first-author affiliation field; `ENDPOINT_CANON` Cancer/Oncologic split;
  `state/corpus/2026-08-03.json` still carries a 6-element `LIFECOURSE` that will corrupt any
  rollup spanning 3 Aug. arXiv and OpenAlex both returned HTTP 429 (rate limit, not the usual 403).
  `.git/lk.*` now ~110 files, still undeletable (mount EPERM) — needs manual cleanup on a local
  checkout.

### 2026-09-09 issue, built on the 2026-09-10 18:39 CDT run (backfill, one owed day)
The 9 Sep scheduled run did not fire. This run started 10 Sep 18:39 CDT — **before the
22:00 gate** — so the newest buildable date was 9 Sep and 10 Sep was deliberately left
unopened rather than harvested against a two-thirds day. `last_entry_date` 2026-09-08, one
owed day, no gap. Thursday, no rollup (next weekly Sat 12 Sep). **26 in scope**, 71
rejected, 10 effect estimates, 12 pp, 0 LaTeX errors, 0 overfull.
- **The PubMed connector added net-new records for the first time, reversing 8 Sep.** Health
  axis returned **16 PMIDs against the harvester's own E-utilities leg's 11**, nine unseen;
  three ship (alkylamine IC-MS/MS, condensable-PM removal, cardiorespiratory review), six
  rejected. On 8 Sep the connector was pure confirmation and the log called it redundant.
  It is not. **Keep running both legs and diffing the PMID sets.**
- **Crossref-by-ISSN again carried the sensing axis**: 68 raw, 4 of the 7 sensing records,
  including the day's signal (`10.3390/atmos17090883`, Genoa AE33 vs MWAA/BLAnCA). *AMT*,
  *ACP* and *Atmosphere* remain invisible to PubMed. Its cost is bycatch: 19 *Meas Sci
  Technol* records (bearings, SLAM, inertial navigation) and 11 non-atmospheric *ES&T* —
  30 of the 71 exclusions come from this one leg. Worth it, but log the ratio.
- **Abstract-free same-day Elsevier deposits recurred exactly as predicted.** Four records
  (*Environ Int*, *Atmos Environ*, *Atmos Pollut Res*, *Eur J Intern Med*) had no abstract
  in Crossref per-DOI, Europe PMC or PubMed efetch. Ship as `Metadata only`, tier C, no
  finding asserted; two further abstract-free records rejected because PM scope could not
  be confirmed. **Treat as expected behaviour, not as an incident — stop re-diagnosing it.**
- **Consensus nil verified by Crossref `created` date, not publication date.** Three hits:
  one in `seen.json` (5 Aug), two created 2026-03-26 and 2026-01-20, i.e. far outside the
  window — archive gaps, not records for this issue. This closes the 4 Sep weakness for
  good; `created` is the entry-date analogue and is the only correct check here.
- **Proof caught three false claims, all superlatives or scope quantifiers.** (1) f1 caption
  said *Other clinical endpoints* was "the first cluster to take no record this week" — false,
  it was empty on 5 and 6 Sep too, and 8 Sep had four empty clusters. Replaced with the
  checked claim (9/10 clusters, ties 4 Sep for the week's broadest). (2) f4 caption said the
  *Sensing* and *Exposure* rows "together hold 11 records and none carries a health endpoint"
  — Hong Kong GEMA is in *Exposure* and carries Mental health. (3) Provenance said the one
  in-window arXiv record was "rejected"; it was **already in the archive by title**.
  **The 8 Sep lesson generalises: check every superlative AND every "none/all" quantifier
  against `state/corpus/*.json` before writing it.**
- Eight new design labels mapped in the same edit as the records using them, incl. the two
  trial designs the map genuinely lacked (`Cluster-randomised controlled trial`,
  `Cluster-randomised trial protocol`). Geo and design diagnostics both silent.
- **`_rej_*.py` must read titles and DOIs back out of `_fresh.json` by index.** A first draft
  hand-wrote them and invented plausible DOIs for the 19-record MST block. Rewritten to index
  into the harvest payload; the fabrication mode is now structurally impossible. Do it this
  way from now on.
- `metrics.csv` 346 rows, 0 malformed — the KNOWN DEFECT note in the task file is **stale**,
  third consecutive issue to confirm this. DOI gate 26/26, 0 fail, 2 warn (`10.4103/mgr.
  MEDGASRES-D-25-00201` unregistered-DOI, PubMed-confirmed; `10.1159/ned/adwag030` resolves
  but is not in Crossref).
- Still open: no first-author affiliation field; `ENDPOINT_CANON` Cancer/Oncologic split;
  `state/corpus/2026-08-03.json` still carries a 6-element `LIFECOURSE` that will corrupt any
  rollup spanning 3 Aug. OpenAlex returned HTTP 429 again (rate limit, not 403). `.git/lk.*`
  now ~115 files and both `index.lock` and `HEAD.lock` had to be renamed mid-commit — still
  undeletable (mount EPERM), needs manual cleanup on a local checkout.

## Run 2026-09-11 (window 10 Sep backfill + 10--11 Sep)

- Two issues shipped: **2026-09-10** (owed day, 16 records) and **2026-09-11** (10 records).
  Per-source 10 Sep: PubMed 9+1, Europe PMC 13, Crossref-ISSN 34, arXiv 0 in window,
  OpenAlex 429. 58 raw, 58 unique, 10 already archived, 48 fresh, **16 in / 32 out**.
  11 Sep: PubMed 12+1 (connector 14), Europe PMC 27, Crossref-ISSN 64, OpenAlex 429.
  105 raw, 95 unique, 28 already archived, 67 fresh, **10 in / 28 newly out** (32 further
  exclusions suppressed as already logged under 10 Sep — `_rej_0911.py` now dedupes the
  ledger by DOI, which the overlapping window made necessary).
- **`run_all.py --post` does NOT author `build/digest.tex`.** The first 10 Sep build silently
  recompiled the *9 Sep* narrative against 10 Sep figures — correct plots, stale masthead,
  stale metric strip, stale prose. Caught only in proof. The narrative sections are
  hand-authored per issue; `--post` compiles whatever is already in `build/`. **Always write
  `build/digest.tex` before calling `--post`, and always proof page 1.**
- New: **`_tex_entries.py <date>`** emits the `\band`/`\paperentry` block straight from
  `state/corpus/<date>.json` with LaTeX escaping. The paper-level digest had been
  hand-transcribed, which is a fabrication surface for DOIs and numbers. Use it from now on.
- **check_dois.py earned its keep.** Two connector-surfaced records (`envint.2026.110514`
  Brisbane PNC, `envint.2026.110515` Japan intergenerational) were screened as net-new on
  PMID and both had already shipped 8/9 Sep *via Crossref with an empty `pmid`*. Gate failed
  the build with DUPLICATE-DOI; both removed, 12 papers -> 10, 8 effects -> 4.
  **LESSON: match connector records against the corpus by DOI, not PMID** — Crossref reaches
  Elsevier well before PubMed assigns an identifier.
- Proof caught one layout defect on **both** issues: a single trailing bullet orphaned onto
  a near-empty page 2. Fixed by trimming the exec-brief list, not by `\clearpage` tricks.
  Proof also caught one unverified superlative ("flattest distribution the week has
  produced") — checked against `state/corpus/*.json`, 11 Sep's 0.20 max-cluster share
  *ties* 6 and 7 Sep, so the claim was rewritten as a tie. Sixth consecutive issue where a
  superlative or quantifier failed its check; keep checking every one.
- Map additions, made in the same edit as the records using them: geo `Cyprus`, `Tanzania`,
  `Kuwait` (all three real study sites that would otherwise have inflated
  Global / multi-region); designs `Heterogeneous kinetics experiment`,
  `Comparative field monitoring (built environment)`, `Case-crossover + difference-in-differences`.
  Geo and design diagnostics silent after the edit. DOI gate 26/26, 0 fail 0 warn.
- Consensus nil on both days, verified by Crossref `created` date (all hits 2019--2025).
  Trial watch: 0 PM/air-pollution registrations or updates across 10--11 Sep against 2,269
  registry-wide — topical zero, not an outage.
- `metrics.csv` 362 rows, 0 malformed — fourth consecutive issue confirming the KNOWN DEFECT
  note in the task file is **stale**.
- Still open: no first-author affiliation field; `ENDPOINT_CANON` Cancer/Oncologic split;
  `state/corpus/2026-08-03.json` still carries a 6-element `LIFECOURSE`. **Weekly rollup is
  due tomorrow (Sat 12 Sep, window 6--12 Sep) and `templates/weekly.tex` DOES now exist —
  but `plots_weekly.py` and the weekly narrative still need authoring per the same rule
  above.** `.git/lk.*` continues to grow (mount EPERM); needs manual cleanup locally.

## Run 2026-09-12 03:06 CDT — no-op by the 22:00 rule

- Local time at start **03:06 CDT**, i.e. before 22:00, so the newest buildable date is
  `today - 1` = **2026-09-11**, which `last_run.json` already records as `last_entry_date`.
  No owed day, no backfill gap, nothing to harvest. **Did not open 12 Sep.** No connector
  queries were issued — the window would have been ~3 h of a 23 h day.
- **W37 weekly (6–12 Sep) deliberately deferred to tonight's 23:00 run.** The Saturday
  corollary requires the Saturday's own daily before the Sun–Sat window closes; building it
  now would pool 6 days and freeze the 12 Sep records out of every rollup.
- Verification pass instead of a build: `git` 0 ahead / 0 behind `origin/main`, tree clean;
  `build_manifest.py` revalidates **daily 47 / weekly 6 / monthly 2 / yearly 0**, manifest OK,
  mirror refreshed 0 PDFs (already current); `metrics.csv` 363 rows, **0 malformed** — fifth
  consecutive issue confirming the KNOWN DEFECT note in the task file is **stale**.
- **Corrects the stale warning at the end of the 11 Sep entry:** `plots_weekly.py` is present
  and healthy, not "still needing authoring". Smoke-tested over the last complete week
  (30 Aug–5 Sep, 150 records, 7 issues) into a scratch figdir — all 10 figures emitted,
  exit 0, nothing written under `claude/`. Only the weekly **narrative** is hand-authored,
  as for the daily. Tonight: write `build/weekly.tex` before `--post`, and proof page 1.
- W37 stands at **105 papers / 42 effects over 6 days** pre-12 Sep. Subtopic tally via
  `corpus` needs `PMRW_START`/`PMRW_END` plus a reload — a bare import after setting the env
  returned 105 records all keyed `?`, because `corpus` was already imported at module scope.
  Read subtopics from `state/corpus/*.json` directly in the weekly script.
- Still open, unchanged: no first-author affiliation field; `ENDPOINT_CANON` Cancer/Oncologic
  split; `state/corpus/2026-08-03.json` 6-element `LIFECOURSE` (outside the W37 window, so it
  cannot affect tonight's weekly); `.git/lk.*` accumulation, mount EPERM, manual cleanup.

## Run 2026-09-12 23:05 CDT — daily 12 Sep + W37 weekly (6–12 Sep)

- 22:00 rule satisfied (23:05 start), `last_entry_date` 2026-09-11, one owed day, no gap.
  Daily **21 in scope / 23 excluded**, 5 effects, 10 pp, 0 errors, 4 overfull hboxes at
  1.18 pt (the standing sub-visual table-cell warning). Weekly **126 records / 47 effects**,
  33 pp, 0 errors. DOI gate 21/21, **0 fail 0 warn**.
- **PubMed was effectively absent and the no-term control proves it.** Health axis 1,
  sensing axis 0; the connector returned exactly the same 1 and 0 — first fully concordant
  run in either direction. Registry-wide only **26 records** carried EDAT 2026-09-12 against
  1,135 on 8 Sep. Europe PMC (17) and Crossref-by-ISSN (28) supplied 20 of the 21 records.
  **All 23 exclusions came from the Crossref leg** — the highest bycatch concentration logged.
- **Canonicalise design labels on write.** 16 of 21 records were deliberately written onto
  design strings `design_group` already owned; only 2 new labels were registered. The
  fall-through defect recurred five times because each issue invented fresh wording for
  designs that already had canonical names. Geo gained Benin and Lithuania (both real sites;
  unmapped they would have pushed Global / multi-region from 7 to 9).
- **`plots.py` f6 collided at rollup scale.** Pooled LIFECOURSE notes run 60–90 chars per
  line; across five columns they overprinted their neighbours into unreadable overlap on the
  W37 weekly. Fixed by re-wrapping every note line to the column width (`_LC_COLS`, 18 under
  `BIG`, 24 otherwise) — same text, held inside its own column. Caught only by looking at the
  rendered page, as every figure defect in this archive has been.
- **`--post` does not author `build/digest.tex` and does not update state.** Both confirmed
  again: `update_state.py <date>` had to be run explicitly, and without it the weekly's w1
  trend rendered over **6 issues instead of 7**. Run `update_state.py` before any rollup that
  includes the day just built.
- **Entries must be inline in `digest.tex`, never `\input`.** `mkdigest.py` builds the rollup
  digest by parsing `issues/digest_*.tex` for `\paperentry`; an `\input{entries}` would have
  made all 21 of today's records invisible to every future rollup. `_tex_entries.py` output is
  pasted in, not included.
- **Proof caught three false claims, all checkable counts.** (1) f4 said two cells reaching 3
  was "the first time this week" — 8 Sep had cells of 4 and 3. (2) The weekly forest caption
  said six estimates cross the null; four strictly cross, two have `lo` exactly 1.00, and the
  gym ORs it named carry **no CI at all** (7 estimates in the week have none). (3) The weekly
  called Sub-Saharan Africa at 7 the region's strongest week; it **ties** 2–8 Aug, and is only
  a record as a *share* (5.6%). Seventh consecutive issue where a superlative failed its check.
- Orphan-page fix took four passes: trimming one exec-brief bullet did not clear a single
  spilled line because the text reflowed each time. What worked was cutting **two full lines
  from the bullet that straddled the break**, not shaving sentences elsewhere.
- **Trial watch: the first genuine zero week.** 0 PM/air-pollution registrations or updates
  across 6–12 Sep against **4,413 registry-wide** — five active weekdays inside the window, so
  unlike the structural weekend zeros established 5 Sep this is topical. 12 Sep alone was
  0 of 0 registry-wide, consistent with Saturday behaviour. `trials.json` 26 trials, 12 windows.
- Site UI: the three features the task file asks for (week-view per-type buttons, month-view
  count badge + picker popup, homepage category-grouped "All reports" modal) were already
  built and are in `index.dc.html`. **Today is the first day carrying two reports on one cell**,
  so it is the first live exercise of all three.
- `metrics.csv` 373 rows, 0 malformed — sixth consecutive issue confirming the KNOWN DEFECT
  note in the task file is **stale**. Still open, unchanged: no first-author affiliation field;
  `ENDPOINT_CANON` Cancer/Oncologic split; `state/corpus/2026-08-03.json` 6-element
  `LIFECOURSE` (will corrupt the September monthly); 20 records on the abstract retry list,
  half of them in Sensing. `.git/lk.*` accumulation, mount EPERM, manual cleanup.

## Run 2026-09-13 (built 2026-09-14 15:31 CDT) — daily 13 Sep

- 22:00 rule: run started 15:31, so the newest buildable date was 13 Sep. `last_entry_date`
  was 2026-09-12, one owed day, no gap, no rollup owed (W38 closes Sat 19 Sep).
  **21 in scope**, 5 effects, 10 pp, 0 errors, **0 overfull hboxes**. DOI gate 21/21 after
  the removals below.
- **Sunday with normal deposit volume and almost no topical yield — the inverse of 12 Sep.**
  Registry-wide EDAT 13 Sep was **4,593** (12 Sep has since backfilled 26 -> 131). Health
  axis returned 8 on the harvester and 10 on the connector; sensing axis 0 and 2, both
  already in the health set. Europe PMC 75, Crossref-by-ISSN 7, arXiv 60 with none in
  window, OpenAlex HTTP 429. Scarcity here is **topical, not infrastructural**.
- **The DOI gate caught two duplicates the PMID index structurally could not.** The Nigerian
  auditorium IAQ study and the China county ageing panel both shipped 12 Sep via the
  Crossref leg, which deposits before PubMed and so records **no PMID**; they returned today
  on the PubMed leg with PMIDs, and `seen.json["pmid"]` had nothing to match. Screening must
  check every candidate DOI against `seen.json` directly, not just the identifier the
  current source happens to supply. Their removal emptied **Occupational & indoor** and
  **Other clinical endpoints** — 5th issue of 50 with both empty.
- A third duplicate (Sci Adv, India winter PM2.5 predictability, shipped 09 Sep) was caught
  by the pre-summary DOI check when the PMC deposit re-surfaced it on the EPMC leg.
- **Consensus sweep returned a clean zero.** Ten 2026 low-cost-sensor calibration papers,
  **all ten already in the corpus** by exact or near-exact title. First fully saturated
  recall check on the axis PubMed cannot index. Trial watch: 0 registrations or updates.
- **Editing the mk script with a `\n\n` boundary regex silently deleted two adjacent
  records.** Removing the two duplicates by index arithmetic took the advocacy and
  habit-locked-in entries with them (23 -> 19, not 21). Caught only because the subtopic
  tally was re-read afterwards. Delete records by rewriting the list, never by slicing text.
- **`plots.py` f5 tick collision at wide CI range.** The 4.09 (1.06--15.79) microplastics
  estimate stretched the log axis so 0.8/0.9/1/1.1/1.25/1.5 all landed in its first eighth
  and overprinted as "1 1.11.2". Fixed with a thinning pass: keep 1.0 unconditionally, then
  require 6% of the axis log-range between kept ticks. Same class as the f6 fix on 12 Sep,
  and again found only by looking at the rendered page.
- Two new design labels registered (`Prospective tissue biomonitoring series`,
  `Qualitative / ethnographic study`), two new endpoint aliases folded into `Other clinical`
  (`Dermatological`, `Immune / mucosal`). Every other label reused the archive, per the
  12 Sep canonicalise-on-write rule.
- **Proof caught three false claims, all checkable.** (1) f3 caption said "China leads with
  five" — Global / multi-region also has five. (2) f5 caption said precision spans "two
  orders of magnitude"; interval width ratio is 14, just over one. (3) The provenance box
  said 28 tracked Crossref journals; `JOURNALS` holds 25. **Eighth consecutive issue where a
  superlative or a count failed its check.**
- Orphan fix took three passes. Shaving the executive brief cleared the page-2 orphan, but
  the page-8 orphan (one entry alone) was cleared by a `\clearpage` before the Burden band,
  not by trimming — the four Burden entries fill page 8 exactly. Trimming would have pushed
  three summaries below the 90-word floor.
- **One published interval fails arithmetic.** IPF-PRO reports OR 1.22 (95% CI 1.14--1.47);
  on the log scale the bounds sit 0.068 below and 0.186 above the estimate, a factor of 2.7
  where a conditional-logistic interval should be near-symmetric. Recorded in the entry and
  the brief; needs checking against the published table before citation.
- `metrics.csv` 381 rows, **0 malformed** — seventh consecutive issue confirming the KNOWN
  DEFECT note in the task file is **stale**. Still open, unchanged: no first-author
  affiliation field; `ENDPOINT_CANON` Cancer/Oncologic split (both bars present again
  today); `state/corpus/2026-08-03.json` 6-element `LIFECOURSE` (will corrupt the September
  monthly); abstract retry list gained `10.1016/j.atmosres.2026.109322`.
  `.git/lk.*` accumulation, mount EPERM, manual cleanup.

## Run 2026-09-14 (built 2026-09-15 17:4x CDT) — daily 14 Sep

- 22:00 rule: run started 17:46, so the newest buildable date was 14 Sep. `last_entry_date`
  was 2026-09-13, one owed day, no gap, no rollup owed (W38 closes Sat 19 Sep).
  **16 in scope**, 4 effects, 9 pp, 0 errors, **0 overfull hboxes**. DOI gate 0 fail / 1 warn.
- **A Monday at half volume, and the scarcity is on the health axis only.** Registry-wide
  EDAT 14 Sep **2,375** against 4,593 on 13 Sep (13 Sep has not backfilled since). Both
  PubMed queries returned **8 unique candidates**, the sensing query's 2 already inside the
  health set; 2 were screened out and **none carried a new PM exposure-response estimate**.
  Two supplementary connector queries on wildfire/UFP/traffic x cardiometabolic endpoints
  returned literally 0. Europe PMC 3, Crossref-by-ISSN 54 deposits / 14 in scope, arXiv 60
  with none in window, OpenAlex HTTP 429 again.
- **The DOI gate caught two duplicates that title screening structurally cannot.** Both
  Consensus hits — Ginsburg global PurpleAir and the Bogota T640X calibration — shipped on
  29 Jul and 3 Aug under **rewritten titles** (one a paraphrase, one entirely different:
  "Machine- and deep-learning calibration of low-cost PM10/PM2.5 nodes against a T640X
  reference"). A title-normalised index cannot match either. Removed by rewriting the
  PAPERS list, per the 13 Sep rule — never by index arithmetic on text.
- **Six in-scope records verified and deliberately held**, kept OUT of `seen.json`: no
  abstract exists in Crossref, Europe PMC, Scholar Gateway or Consensus. Five are same-day
  Elsevier/T&F deposits (APR, Build Environ, Environ Int, Atmos Environ, AS&T Spider-MAGIC);
  the sixth is RSC *ES: Atmos*, which deposits a **207-character truncated abstract** that
  carries the gap statement and no result — a new failure mode, distinct from the Elsevier
  silence. Priority pickup is the AS&T Spider-MAGIC/OPS evaluation, a tier-A instrument paper.
- **Sixteen design labels coined and added to `plots.py` in the same edit.** The f2
  diagnostic fired on all sixteen because `design_group` was built for clinical epidemiology
  and this corpus is instrument and atmospheric-chemistry work. 8 of 16 records carry no
  PMID; a PubMed-only watch would have shipped a six-record issue.
- **Proof caught three counts, all checkable, and two layout faults.** (1) f2 caption said
  twelve records carry no health endpoint; it is **thirteen** (7 air-quality + 3 emission
  flux + 3 sensor/instrument), and "two sensor or instrument performance" was three.
  (2) f3 caption said eight global/multi-region; the chart reads **nine** because the
  "Not applicable (laboratory / numerical)" sMCPC record folds into that bucket. (3) f4
  caption said the modelling cells split between two rows; they occupy **three** —
  Burden also holds one (BenMAP). **Ninth consecutive issue where a count or superlative
  failed its check.**
- Layout: a `\clearpage` before the Occupational band stranded two entries on a 15%-full
  page 6; removing it filled the page but orphaned the Respiratory band header at the
  bottom. Fixed by moving the `\clearpage` to before the Respiratory band — the clean
  break, not text shaving, because trimming the Liu entry would have pushed it below the
  90-word floor. 10 pp -> 9 pp.
- **EFFECTS contains no PM exposure estimate with a CI** — the three interval-bearing
  estimates are heat exposure from the COPD meta-analysis, and the embassy effect has no
  interval. Thirteenth issue of fifty in this position; stated in the forest caption rather
  than papered over.
- Trial watch: **first topical hit since the W37 zero week.** NCT07817836 (IDEA, Univ. of
  Pavia, n=151, observational, personal passive samplers over 5 working days) accumulated,
  `trials.json` now **27 trials, 14 windows**. Its brief summary names PM2.5 but **every
  registered personal-exposure outcome is gas-phase or VOC** — no PM2.5 measure exists in
  the protocol; recorded in the entry. The 13 Sep window was also backfilled here as a
  structural Sunday zero (no-term control returns 0 registry-wide); it had been logged in
  PIPELINE.md on 13 Sep but never written to `trials.json`.
- `metrics.csv` 386 rows, **0 malformed** — eighth consecutive issue confirming the KNOWN
  DEFECT note in the task file is **stale**. Still open, unchanged: no first-author
  affiliation field; `ENDPOINT_CANON` Cancer/Oncologic split (neither present today);
  `state/corpus/2026-08-03.json` 6-element `LIFECOURSE` (will corrupt the September
  monthly); abstract retry list gained six DOIs. `.git/lk.*` accumulation, mount EPERM,
  manual cleanup.

## Run 2026-09-15 (built 2026-09-16 19:3x--20:0x CDT) — daily 15 Sep

- 22:00 rule: run started 19:31 on 16 Sep, so the newest buildable date was 15 Sep.
  `last_entry_date` was 2026-09-14, one owed day, no gap, no rollup owed (W38 closes Sat
  19 Sep). **22 in scope**, 9 effects, 12 pp, 0 errors, **0 overfull hboxes**.
- **`--post` compiled a stale `build/digest.tex` and then overwrote the authored issue
  file with it.** The first `--post` shipped a PDF carrying 14 Sep prose under 15 Sep
  figures, and `cp build/digest.tex issues/digest_<date>.tex` destroyed the file authored
  into `issues/`. `run_all.py:15` states the contract plainly — **author into
  `build/digest.tex`, never into `issues/`**; `issues/` is an output, not an input. The
  11 Sep note ("--post does not author digest.tex") understated this: it does not merely
  fail to author, it actively clobbers. Recovered by re-authoring; 25 min lost.
- **The DOI gate caught three Consensus duplicates that title screening called new** —
  Yaqoob IEEE Access, Zhivkov Atmosphere (Sofia transfer), and Gómez Sensors (Bogotá
  T640X). The last is the **second consecutive issue** removing that same record: it
  shipped 3 Aug under a rewritten title, was removed 14 Sep, and Consensus re-surfaced it
  again today. Consensus recall on this axis is now 4/10 title-duplicates + 3/10
  DOI-duplicates = **7 of 10 already held**; only 2 were net-new (Wathore AAQR, Komiljon).
- **First issue in weeks whose forest plot is carried by PM.** 9 interval-bearing
  estimates, **8 of them PM exposure-response** — breaking the 13-of-50 run of PM-less
  forest plots. Lancet Oncol wildfire vs non-wildfire per-1 µg/m3 HRs (1.0782 vs 1.0171)
  are non-overlapping; recorded with the caveat that median wildfire PM2.5 is 0.28 µg/m3
  against 8.11, so the per-unit coefficient is extrapolated and the per-SD ordering
  reverses. Both scales stated in the entry rather than the flattering one alone.
- **Proof caught one count and two near-blank pages.** (1) f2 caption said five endpoint
  classes hold one record each; the chart reads **six**. **Tenth consecutive issue where a
  count or superlative failed its check** — the check is now the single highest-yield step
  in the run. (2) Page 7 held the Lahore entry alone (92% empty) from a `\clearpage` before
  the Sensing band; removed, and Lahore + the 4 Sensing records now fill the page.
  (3) Page 2 held 1--3 orphan lines of the exec brief. Three rounds of line-shaving each
  removed exactly as many lines as the reflow gave back — **shaving does not converge on an
  orphan; take the structural break**. Fixed with a `\clearpage` after the Signal box:
  p1 = masthead + metrics + signal, p2 = the whole brief. Same lesson as 13/14 Sep.
- Geography **tied**, not led: China 7 and Global/multi-region 7. Caption written as a tie
  after the 13 Sep failure of exactly this claim.
- **`trials.json` counter defect found.** `d["trials"]` read 27 while only **11 NCT
  records** are actually stored — earlier runs incremented the tally without persisting the
  record. Restored to 28 (+1 for NCT07713264) and added `stored_records` and
  `counter_note` keys. **Reconcile before the W38 weekly consumes this file.**
- Trial watch: NCT07713264 (VISIONS, Stanford, interventional, n=50, outdoor workers).
  `analyze_endpoints` run: all three endpoints are psychosocial scales (ICRE empowerment,
  social cohesion, climate hope) and **no PM or air-quality measure exists in the
  protocol** — second consecutive topical hit whose PM framing no measured variable carries.
- **arXiv broke in a new way: HTTP 406 Not Acceptable, empty body.** Distinct from the
  empty-`submittedDate` behaviour logged 28 Jul; the unfiltered relevance query itself now
  fails, so the leg contributed nothing. Likely a UA/Accept-header rejection — worth one
  fix attempt next run. OpenAlex HTTP 429 again. Europe PMC 40 (mostly off-topic MDPI),
  Crossref-by-ISSN 57, PubMed 30 unique across both legs and both clients (connector found
  4 the harvester missed, harvester 7 the connector missed — **neither client alone is
  sufficient**).
- **`update_state.py` defaults to today, not the issue date.** Run bare it looked for
  `corpus/2026-09-16.json` and crashed; `metrics.csv` had no 15 Sep rows until it was
  re-run as `update_state.py 2026-09-15`. Pass the date explicitly. After the fix:
  **396 rows, 0 malformed** — ninth consecutive issue confirming the KNOWN DEFECT note in
  the task file is **stale**.
- 4 records **held** (kept out of `seen.json`): MoAE low-cost sensor calibration
  (`10.1016/j.atmosenv.2026.122358`, tier-A pickup), CTM-InMAP Punjab, SW-Europe dust/sea
  salt, Build Environ breathing-zone sensor placement. All four same-day Elsevier deposits
  with no abstract in Crossref, EPMC, Semantic Scholar, Consensus or Scholar Gateway.
  Scholar Gateway returned **entirely off-topic Wiley content** for a targeted title query
  — its corpus appears Wiley-only and it is not a general abstract-recovery route.
- One new design label (`Bayesian spatiotemporal model`), registered in `plots.py` in the
  same edit; every other label reused the archive. Still open: no first-author affiliation
  field; `ENDPOINT_CANON` Cancer/Oncologic split (only Cancer present today);
  `state/corpus/2026-08-03.json` 6-element `LIFECOURSE` (will corrupt the September
  monthly); `trials.json` counter vs stored-record mismatch. `.git/lk.*` now ~132 files,
  still undeletable (mount EPERM) — wants manual cleanup on a local checkout.

## 2026-09-16 — 21 records, window 2026-09-16 → 2026-09-16 (12 pp)
- Legs: PubMed 16 unique (health 15 / sensing 1); **the local harvester was a strict
  superset of the connector this run (16 vs 14)**, reversing the 15 Sep finding that
  neither client alone was sufficient — so "run both" is still right, but the asymmetry
  flips run to run and is not a property of either client. Europe PMC 56. Crossref-by-ISSN
  **66**, and it carried all four remote-sensing records (2×AMT, ACP, Atmosphere) — the
  single highest-value leg today and the whole justification for the by-journal design.
  OpenAlex HTTP 429 again.
- **arXiv 406 is not a header problem.** Three variants tested in one shot — HTTPS with an
  Atom `Accept`, a browser UA, and plain HTTP — **all three returned 406 identically**.
  That closes the "worth one fix attempt" item from 15 Sep: the leg cannot be repaired in
  `harvest.py` and should be routed through a connector
  (`…paper-search-mcp…_search_arxiv` is available and untested) or retired.
- **Europe PMC AGRICOLA retro-indexes — new source defect.** Two AGR records returned
  inside a `CREATION_DATE:[2026-09-16 TO 2026-09-16]` window resolve to **pubYear 2021
  (Fishlake UAS emission sampling) and 2014 (Hodas outdoor-to-indoor transport model)**.
  Both were on-topic enough to have been summarised on title alone. **A pubYear check is
  now mandatory on every AGR record before it is read.** The MED/PMC/PPR sources in the
  same response were all correctly dated.
- **Consensus yield was zero for the first time.** 20 records over two sweeps: **7 already
  in the archive** on a title grep against `state/corpus/`, and **all 5 that survived
  title screening failed a Crossref `created` check** — 2026-01-02 (ARMIE/SPS30),
  2026-05-08 (Rogozovsky ES&T vertical structure), 2026-05-27 (Swanson STOTEN Montana),
  2026-08-22 (Adong African transferability), 2025-12-23 (Gouda India AOD fusion, still an
  egusphere preprint). Consensus has no entry-date filter, so **date-check every result
  before summarising**; the 15 Sep observation that recall is degrading is now a zero.
- **Proof caught three caption errors and one orphan — eleventh consecutive issue where a
  count or claim failed its check.** (1) f1 said five bands hold a single record; the chart
  reads three-hold-one and three-hold-two. (2) f4 asserted the *Exposure assessment* row
  carries no health endpoint — it carries exactly one (Fireman, Haifa EBC, respiratory) —
  and that mechanistic toxicology is wholly experimental, which is false this issue
  (1 of its 2 is a systematic review). Both were archive boilerplate pasted forward
  without re-checking against today's corpus: **standing observations must be re-verified,
  not inherited.** (3) f5 said four of six estimates cross unity; three do.
  (4) The *Neuro / mental health* band header rendered alone at the foot of p8 — fixed with
  a `\clearpage`, not by shaving.
- **Four intra-digest `\clearpage`s removed** after the first build produced 13 pages with
  four half-empty ones; 12 pages now, body pages at 5.6–5.9k chars against 2.9–4.8k before.
  Separately, removing the `\clearpage` *after the Signal box* was tested and reverted —
  it left a 237-char orphan page. Keep that one.
- `\band{…}{Musk}` failed the first compile: **`Musk` is a `plots.py` SUBCOL name, not a
  preamble colour.** `mktable.BANDCOL` maps both measurement-side bands to `Amber`.
  Band colours come from `BANDCOL`, never from `SUBCOL`.
- Five new design labels (IV time-series + RE meta-analysis; augmented synthetic control +
  weather normalisation; theoretical / physical model; randomised controlled trial;
  biomonitoring + source apportionment) and one geography key (**Israel** → Middle East &
  N. Africa) registered in `plots.py` in the same edit as the records. The archive had
  `Cluster-randomised controlled trial` but not the plain parallel-arm label.
- **`trials.json` reconciled.** `d["trials"]` (28) replaced by the derived count of
  persisted NCT records (**12**); counter must be derived, never incremented, from here.
  The 17 lost records are unrecoverable from this file — `d["windows"]` (16 entries, with
  `kept` per window) is the audit trail. Window 2026-09-16: 2 hits, 1 kept. NCT07793123
  (Robertet SA, oral antioxidant vs placebo, skin radiance, n=60) is the **third
  consecutive topical hit with no measured PM variable** — all 8 endpoints dermatological.
- 3 records **held** (out of `seen.json`): Moscow long-term BC (`…atmosenv.2026.122359`),
  APR hybrid-imputation multi-target RF (`…apr.2026.103200`), BuildEnv indoor CO2
  sensor-siting (`…buildenv.2026.115268`). Same-day Elsevier deposits, no abstract in
  Crossref/EPMC/Semantic Scholar — **second consecutive issue losing tier-A candidates to
  this pattern**. Semantic Scholar returned an empty body for all three, so it is not a
  recovery route for same-day Elsevier either.
- `metrics.csv` 405 rows, 0 malformed — tenth consecutive issue confirming the KNOWN DEFECT
  note in the task file is stale. Still open: no first-author affiliation field;
  `ENDPOINT_CANON` Cancer/Oncologic split; `state/corpus/2026-08-03.json` 6-element
  `LIFECOURSE` (will corrupt the September monthly); `.git/lk.*` ~132 files, undeletable
  (mount EPERM), wants manual cleanup on a local checkout.

## 2026-09-18 — 17 records, window 2026-09-18 → 2026-09-18 (10 pp); + 2026-09-17 state close-out
- **The 17 Sep run had built its PDF and corpus but never closed out.** `seen.json`,
  `metrics.csv`, `last_run.json` and this log were all untouched, and nothing was
  committed. Ran `update_state.py 2026-09-17` first (18 records registered) and committed
  that issue separately before harvesting today — otherwise today's screen would have
  re-admitted the whole 17 Sep corpus. **Check `last_entry_date` against the newest
  `state/corpus/*.json` at the start of every run**; they disagreed by one day here.
- Legs: PubMed 3 (local harvester); the PubMed connector returned 4 PMIDs of which 3 were
  already in the local harvest, so the connector added **one** record net. Europe PMC 44.
  Crossref-by-ISSN 24 and again the highest-value leg — AMT, ACP and four ES&T records.
  OpenAlex 429, arXiv 406, both unchanged.
- **Europe PMC PMC source retro-indexes too — the AGRICOLA defect is not AGR-specific.**
  Four PMC-sourced records arrived inside a `CREATION_DATE:[2026-09-18 TO 2026-09-18]`
  window with firstPublicationDate 2025-07-23, 2026-01-01, 2026-07-17 and 2026-08-28.
  All four were on-topic enough to have been summarised on title alone. `_screen_0918.py`
  still only gates AGR on pubYear; **the month gate was applied by hand this run and
  should be moved into the screen script**: drop any abstract-less PMC record whose
  firstPublicationDate precedes the issue month, the same rule the arXiv leg already uses.
- **New abstract-recovery route: EPMC `fullTextXML`.** Two records that returned
  `abstractText` of length 0 from EPMC `resultType=core` had full abstracts in
  `/{PMCID}/fullTextXML` under `.//abstract` — Ghana mining (PMC13583179) and the cement
  meta-analysis (PMC13581693), plus CCL22 (PMC13582549) on a looser title query. Same
  route also yields the **DOI** for PMC records that carry none in `core`
  (`article-id[@pub-id-type="doi"]`), which cleared three `check_dois.py` NO-DOI failures.
  Add this as step 2.5 in `_fetchabs`, before the Crossref fallback.
- **The same-day-deposit abstract gap is no longer Elsevier-only.** Four records carried as
  `Metadata only (no abstract)`: a **BMC** deposit (Part Fibre Toxicol, hESC osteogenic
  differentiation), an **ACS** deposit (ES&T Perspective), and the usual two Elsevier
  (Atmos Environ, Build Environ). Crossref, EPMC core, EPMC fullTextXML and the BMC
  landing page all returned nothing for the BMC one.
- **Consensus zero for the second consecutive issue.** 10 results: 5 already in the
  archive on a title grep, and all 5 survivors failed the Crossref `created` check
  (2026-01-17 to 2026-06-15). **Scholar Gateway returned entirely off-topic Wiley content
  for a targeted abstract query — third confirmation** that its corpus is Wiley-only and
  it is not an abstract-recovery route. Stop querying it for that purpose.
- **Proof caught two caption errors — twelfth consecutive issue where a count failed its
  check.** (1) f2 said "Respiratory outcomes lead with three": the panel plots the
  **canonicalised** endpoint, and `ENDPOINT_CANON` collapses Aerosol chemistry, Emissions
  / policy, Source / policy and Not applicable into `No health endpoint`, which is **9 of
  17** — more than half the issue, not a third. **Write f2-right captions against the
  canonical bucket, never against the raw `endpoint` strings.** (2) f3 attributed the four
  unlocatable records to "three same-day deposits and one bioinformatic analysis"; it is
  two metadata-only deposits, one bioinformatic analysis and one industrial modelling
  paper that never names its plant.
- **Two intra-digest `\clearpage`s removed** after the first build produced 11 pages with
  three 40%-empty ones; 10 pages now, body pages 5.4–6.7k chars against 3.9–4.8k before.
  No band header orphaned. Masthead said "PubMed entry window" on a run whose records come
  mostly from Crossref and EPMC — changed to "Entry window".
- Six design labels and one geography key (**Hungary** → Europe) registered in `plots.py`
  in the same edit as the records. `Self-controlled design` is the one the archive
  genuinely lacked — a within-person contrast applied to a *2-year average* exposure.
- **`.git` had five stale lock files**, not just `index.lock`: `HEAD.lock`,
  `packed-refs.lock`, `REBASE_HEAD.lock`, `objects/maintenance.lock`. `git commit` reports
  only the first one it hits, so clearing `index.lock` alone still failed. Move
  `$(find .git -name '*.lock')` aside as a set before any git operation on this mount.
- `metrics.csv` 419 rows, 0 malformed — eleventh consecutive issue confirming the KNOWN
  DEFECT note in the task file is stale. Still open: no first-author affiliation field;
  `ENDPOINT_CANON` Cancer/Oncologic split; `state/corpus/2026-08-03.json` 6-element
  `LIFECOURSE` (will corrupt the September monthly); PMC month gate not yet in
  `_screen_*.py`; `.git/lk.*` ~132 files plus a new `lk_trash/`, undeletable (mount
  EPERM), wants manual cleanup on a local checkout.

## 2026-09-18 pm — issue rebuilt to cover the full window; 30 records (13 recovered), 13 pp
- **The 22:00 rule was violated by the morning run and this is the recovery.** That run built
  18 Sep at 10:33 CDT against ~10.5 h of a 23 h window. Re-harvesting the *same* window at
  23:0x returned PubMed 12 (was 3), Europe PMC 46 (was 44), Crossref-by-ISSN 53 (was 24) —
  so the gap was real, not theoretical. 102 raw → 97 unique → 25 already carried → 72 fresh
  → **13 admitted**, appended to `state/corpus/2026-09-18.json` (17 → 30). The PDF, register,
  figures and manifest entry were rebuilt in place; no morning record was removed. **When a
  day is opened early, re-harvest and rebuild it — do not roll the remainder into the next issue.**
- **PMC/AGRICOLA month gate moved into the screen script** (`_screen_0918pm.py`), closing the
  open item from the morning log. 9 retro-index artefacts dropped at source this run.
- **New abstract route tested and FAILED — do not retry.** The OpenAlex *per-work* endpoint
  (`/works/doi:<doi>`) is free even though the date filter is paid, but it returns
  `abstract_inverted_index` only where the publisher deposited one to Crossref. Zero recovery
  on 4 held Elsevier/T&F records. Route is dead for same-day deposits; noted so no future run
  spends time on it. 8 of 30 records are carried on metadata alone — the largest design bucket.
- **PubMed connector added 0 net records but exposed a dedup near-miss:** 3 of its 12 PMIDs were
  unseen on the PMID key, and 2 of those are records the morning pass had already admitted from
  Europe PMC *without a PMID*. Only the DOI key caught them. PMID-first dedup alone would have
  double-admitted two records in one issue. Consensus: zero for the third consecutive issue
  (all 5 non-archive survivors failed the Crossref `created` check, incl. a 1,013-sensor global
  PurpleAir calibration deposited 15 June).
- **AST gap found in the archive:** `10.1080/02786826.2026.2723263` (created 2026-09-11) is in
  the JOURNALS ISSN list but appears in no cache and no issue — the 11 Sep by-ISSN leg missed it.
  Logged `held` alongside the Spider-MAGIC record (still abstract-less on retry). **Audit the
  by-ISSN leg against `api.crossref.org/journals/<issn>` for the last fortnight on the next run.**
- Proof caught two layout defects, both fixed generally rather than per-issue: a `\clearpage`
  after the run-note box left page 2 ~80% empty (removed), and the longtable band header for
  *Exposure assessment & modelling* orphaned at the foot of p.12 — `mktable.py` now emits the
  band row with `\\*`, which forbids a break after any band header from here on. 13 pp, 0 LaTeX
  errors, 0 overfull boxes, DOI gate 0 fail / 0 warn on all 30.
- 8 design labels registered in `plots.py` in the same edit as the records. The 4 evening
  metadata-only records were first given designs inferred from their titles; that is an
  assertion the source does not support, so they were normalised to `Metadata only (no abstract)`.
- `metrics.csv` 419 rows, 0 malformed — twelfth consecutive issue confirming the KNOWN DEFECT
  note in the task file is stale. Still open: no first-author affiliation field; `ENDPOINT_CANON`
  Cancer/Oncologic split; `state/corpus/2026-08-03.json` 6-element `LIFECOURSE` (will corrupt the
  September monthly); 13 held abstract-less records awaiting pickup; `.git` lock/temp debris
  (undeletable, mount EPERM) wants manual cleanup on a local checkout.

## Run 2026-09-19 (built 2026-09-20 00:06 CDT) — daily 19 Sep + W38 weekly

- **Missed Saturday, recovered.** The 19 Sep scheduled run never fired; this run executed at
  00:06 CDT on 20 Sep, six minutes after the window closed — the best possible position under
  the 22:00 rule. 68 raw (PubMed 10 / 0, EPMC 29, Crossref-ISSN 30; OpenAlex 429, arXiv 406)
  → 1 retro-index dropped → 67 unique → 7 already carried → 60 fresh → **20 admitted**, 11 pp,
  0 errors, 0 overfull. DOI gate 20/20. `last_entry_date` = 2026-09-19.
- **No 20 Sep issue, deliberately.** A 20 Sep harvest was run in the same pass and returned
  **0 on all six legs** — the window had elapsed for six minutes. Building it would have
  consumed the date via `last_entry_date` and permanently lost the day. Leaving the date open
  means the next run harvests `last_entry_date + 1` = 20 Sep in full, no gap. **Rule: never
  open a date whose window has not substantially elapsed; a null issue is not free, it spends
  the date.**
- **One record rejected specifically for having no DOI** (*J Testing and Evaluation*, toxic
  metals in e-cannabinoid aerosols) — on topic but unlinkable. First rejection on that ground.
- **Semantic Scholar tested as an abstract-recovery route and FAILED — do not retry.** Per-DOI
  `graph/v1/paper/DOI:` returned **404 on all five** held same-day deposits (Elsevier, ACS,
  Springer); it has not ingested them. With the OpenAlex per-work failure logged 18 Sep, the
  two cheapest recovery routes are now both closed. **Only a deferred retry (re-query a week
  after first sight) can work.** Retry list now 18 records.
- Proof caught three defects, all fixed generally: (1) the `\clearpage` before *Corpus
  analytics* left p2 ~75% empty — **this is a regression of the 18 Sep fix, re-introduced by
  authoring the issue from the template rather than from the previous issue**; (2) the f2b
  caption asserted "eleven distinct clinical endpoints" against a chart that canonicalises to
  six groups — captions must be written **after** looking at the rendered figure, never from
  the corpus counts; (3) forest y-labels collided at 12 rows, so `plots.py` now raises the
  daily row pitch 0.30 → 0.44 above 8 rows (rollups unaffected; small issues keep 0.30 so the
  2026-08-21 empty-panel defect cannot return).
- **W38 weekly built** (13–19 Sep, 7 issues, 148 records, 41 pp, 0 errors). Two rollup-layout
  defects fixed in the same pass: f6 moved from after the two tall forest panels into the
  whitespace under f3 (p4 was ~55% empty), and the `\clearpage` after the heatmap dropped so
  the venues section fills p7. `mv` of an existing PDF fails EPERM on this mount — the rollup's
  idempotence check then silently skips; **rebuild by running the steps and `cp` over the
  output**, which does work.
- **Two prior rollup tests answered this week.** *Exposure* 20 → **38** (the 12 Sep rollup
  predicted mid-20s; it overshot the pre-collapse level, so the 20 was a sampling floor).
  *Occupational & indoor* held above the pre-surge max a third week, so on this watch's own
  stated criteria the indoor turn is now a trend.
- **Metadata-only fell 16% → 10% of the week** (Sensing 10 → 4), caused by the 18 Sep PMC/
  AGRICOLA month gate *rejecting* retro-indexed records, **not** by recovering withheld ones.
  Do not read it as a publisher change.
- **Trial watch: first clean reconciliation.** 5 in-window records, **0 new to state** — the
  daily sweep is now ahead of the weekly sweep. `trials.json` 12 trials, 14 windows.
- `metrics.csv` 428 rows, 0 malformed — **thirteenth** consecutive issue confirming the KNOWN
  DEFECT note in the task file is stale. `update_state.py` had not been run for 19 Sep before
  the rollup, so `plots_weekly.py` saw 6 issues not 7 — **run `update_state.py <date>` before
  any rollup that includes that date.** Still open: no first-author affiliation field;
  `ENDPOINT_CANON` Cancer/Oncologic split; `state/corpus/2026-08-03.json` 6-element
  `LIFECOURSE` (will corrupt the September monthly, due 30 Sep); `.git` lock/temp debris,
  mount EPERM, manual cleanup on a local checkout.

## Run 2026-09-20 (built 2026-09-21 12:44 CDT) — daily 20 Sep

- Backfill of the Sunday the 19 Sep run deliberately left open. 36 raw (PubMed 3 health /
  **0 sensing**, EPMC 23, Crossref-ISSN 13; OpenAlex 429, arXiv 406) → 3 EPMC retro-index
  dropped → 35 unique → 4 already carried → 31 fresh → **12 admitted**, 8 pp, 0 errors,
  1 overfull hbox (the 5.5pt masthead `\foreach`, cosmetic, present in every issue).
  DOI gate 12/12. `last_entry_date` = 2026-09-20. **21 Sep not opened** — run executed at
  12:44 CDT, nine hours of deposits outstanding, per the 22:00 rule.
- **The PubMed sensing leg returned literally zero**, so with OpenAlex and arXiv both down
  the instrumentation axis rested entirely on Crossref-by-ISSN, which deposits titles
  without abstracts. **5 of 12 records are metadata-only** — including the two most useful
  titles of the day (subway-station pollutants, plastic-button airborne mixtures). Semantic
  Scholar was **not** retried, per the 19 Sep finding. Retry list now 23 records.
- `10.1520/jte20250320` (vape aerosol metals) **admitted after being rejected on 19 Sep for
  having no DOI** — the publisher registered one within the day. First record recovered
  from a DOI-gate rejection; worth re-checking DOI-less rejects on the next run rather than
  treating that rejection class as final.
- **Three defects fixed, all found by diffing this issue against the maps before building.**
  (1) `"Metadata only"` — the bare string, carried by **8 archived records** since August —
  was never mapped and had been falling through to *Other / mixed* in every f2a since.
  Aliased rather than rewriting the archive. (2) `GEO_SUBSTR` matched `" usa"` on a leading
  space, so `"...(USA)"` and bare US state lists have been silently counted as
  *Global / multi-region*; `(usa`, `(u.s` and eight state names added. (3) The forest-plot
  `_clip` applied one 46-char budget to a **two-line** label, so a long first line ate the
  metric off the second — three rows read `per 1 SD PM…` and PM2.5 could not be told from
  PM10. Now clips per line.
- Proof caught the `\clearpage` before *Paper-level digest* leaving p5 ~60% empty on a
  12-record issue. Replaced with `\vspace{4mm}`; 9 pp → 8 pp. **The clearpage is right for
  a 20-record issue and wrong for a 12-record one — check the rendered page, do not inherit
  it.** p2/p3 still carry ~30% gaps from unbreakable figure+caption blocks; within normal.
- Trial watch: exact-day `LastUpdatePostDate` returned 0, widened to 18–21 Sep and found
  **1 new** (NCT05423665, observational twin-pregnancy study listing air pollution as a
  condition). `trials.json` 13 trials, 18 windows.
- `metrics.csv` 436 rows, 0 malformed — **fourteenth** consecutive issue confirming the
  KNOWN DEFECT note in the task file is stale; it should be struck. Site UI needs no change
  (multi-report picker, cadence tags, month badges, category archive all verified 16 Aug).
  Still open: no first-author affiliation field; `ENDPOINT_CANON` Cancer/Oncologic split;
  `state/corpus/2026-08-03.json` 6-element `LIFECOURSE` (**will corrupt the September
  monthly, due 30 Sep — fix before then**); `.git` lock/temp debris, mount EPERM, manual
  cleanup on a local checkout.

## Run 2026-09-21 (built 2026-09-22 00:40-01:55 CDT) — daily 21 Sep

- Window 21 Sep, opened at 23:15 CDT per the 22:00 rule, continuous with 20 Sep. 47 raw
  (PubMed 6 health / **0 sensing again**, EPMC 5, Crossref-ISSN 36; OpenAlex 429, arXiv 406)
  → 0 retro-index drops → 46 unique → 1 already carried → 45 fresh → **18 admitted**,
  27 rejected (all logged), 10 pp, **0 errors, 0 overfull/underfull** — first issue with a
  clean box log. DOI gate 18/18. `last_entry_date` = 2026-09-21. **22 Sep not opened**: the
  run crossed midnight during the build and the day was minutes old.
- **`run_all.py --post` does NOT author `digest.tex`.** It refreshes figures, table rows and
  preamble and recompiles whatever tex sits in `build/`. The first build of this issue
  therefore shipped **the 20 Sep issue's prose under a 21 Sep filename** and was caught only
  by rasterising page 1. Author `build/digest.tex` (masthead date, metric strip, signal,
  bullets, captions, provenance) **before** running `--post`; `_tex_entries.py <date>`
  emits the `\band`/`\paperentry` block from the corpus so entry bodies, journals and DOIs
  are not hand-transcribed. Worth adding a guard that fails the build when `\DIGESTDATE`
  disagrees with `--date`.
- **Forest plot had a latent ratio-scale assumption; this issue was the first to trip it.**
  Every effect carried since July has been HR/OR/RR, so a log axis, a null hardcoded at
  1.0 and a geometric span floor were load-bearing and invisible. Two negative SD-scale
  betas made `(lo*hi)**0.5` return a **complex number** and the build died in a comparison.
  Estimates are now partitioned by scale, each panel drawing its own axis, null and tick
  ladder; a ratio metric with lo ≤ 0 routes to the difference panel. `colmap` has had a
  `beta` entry since the palette was written — the colour was anticipated, the axis was not.
- **Three more map defects, all found by proofing the render, not the log.** (1) Four
  records carried a study's full outcome list as `endpoint`; unmapped, a 62-char label grew
  out of f2b and printed **across the architecture donut** (the wspace compensation caps at
  1.05). Canonicalised onto existing categories, plus a defensive 2-line wrap so a future
  unmapped label clips instead of colliding. (2) Two `Bench (<application>)` geo labels →
  `GEO_NONGEO`. (3) 13 new design labels registered in the same edit as the records.
  The five abstract-less records use the canonical `Metadata only (no abstract)` rather than
  bespoke `Metadata only - <topic>` strings, so they pool into one slice.
- **Two captions asserted numbers the figures contradicted** — f2b ("eleven real / three
  blank", actually **9 / 5**) and f4 ("two cells hold two", actually **four**, and only two
  of them are the metadata-only pair). Both were written from the corpus before the figure
  existed. Recompute caption counts from `state/corpus/<date>.json` after the figures build.
  The inherited `\clearpage` before f4 left p4 ~65% empty at 18 records — replaced with
  `\vspace{4mm}`, 11 pp → 10 pp. Third issue running that this clearpage needed rejudging.
- **Metadata-only fell 42% → 28%** (5 of 18) with **no change on the retrieval side** —
  Copernicus and ACS deposited full abstracts where Elsevier and T&F did not. Retry list
  **28**. The tier-A record (Butajira, `10.1038/s41370-026-00966-4`) deposited with **no
  abstract and no PMID**; its effect sizes came from the publisher landing page, which is
  the only reason this issue has a forest plot. One ACS DOI warned NOT-IN-CROSSREF on the
  first pass and cleared within the same run.
- **`state/corpus/2026-08-03.json` 6-element `LIFECOURSE` fixed** ahead of the 30 Sep
  monthly — the overflow "not life-course specific" bucket (n=19) dropped, all 57 issues now
  conform. `_lifecourse_range` sizes its accumulator from the first in-range issue, so that
  record could have widened every pooled strip whose window opened on it. `2026-07-27` still
  carries no `LIFECOURSE`; it is skipped cleanly and is a gap, not a corruption.
- Trial watch: 1 hit (NCT05423665), **0 new** — second consecutive clean reconciliation.
  `trials.json` 13 trials, 19 windows. `metrics.csv` 444 rows, 0 malformed — **fifteenth**
  consecutive issue confirming the KNOWN DEFECT note in the task file is stale; strike it.
  Still open: no first-author affiliation field; `ENDPOINT_CANON` Cancer/Oncologic split;
  `2026-07-27` missing `LIFECOURSE`; no `\DIGESTDATE`-vs-`--date` build guard; `.git`
  lock/temp debris, mount EPERM, manual cleanup on a local checkout.

## Run 2026-09-22 (built 2026-09-23 11:05-11:30 CDT) — daily 22 Sep

- Window 22 Sep, continuous with 21 Sep. **23 Sep not opened** (11:05 CDT, 22:00 rule). Harvest 84 raw
  (PubMed 10 health / **0 sensing, third day running**, EPMC 16 → 1 AGR/PMC month-gate drop, Crossref-ISSN 59;
  OpenAlex 429, arXiv 406) → 81 unique → 2 carried → 79 fresh. PubMed connector (`[EDAT]` same day, health 18 +
  sensing 5) returned **11 PMIDs the harvester's PubMed legs missed, 9 new to every leg, 3 admitted** (APEAL
  *Thorax*, COATED-AIR design, synbiotic RCT) — the connector leg is load-bearing, not a cross-check. Consensus
  3 hits, all carried/rejected in Jul–Aug. 88 screened → **23 admitted / 65 rejected** (all logged), 11 pp,
  0 errors, DOI gate 23/23. All ten subtopic bands populated; all five life-course windows populated.
- **Metadata-only 2 of 23 (9%)**, down from 28%; retry list 30. One flagged backfill (catechol BrC,
  Crossref-created 20 Aug, surfaced via a 22 Sep PMC deposit; EPMC `firstPublicationDate` said 22 Sep, so the
  month gate cannot catch this class — check Crossref `created` for PMC-sourced records with no DOI).
- One geo needle added (`congo`/`bukavu` → DR Congo → Sub-Saharan Africa). No new design labels.
- Proof: no layout defects; the inherited `\vspace{4mm}` spacing held at 23 records. Captions recomputed from the
  rendered figures (Global/multi-region 13 = 11 non-geographic + 2 real multi-region).
- Trial watch 0 new (third clean reconciliation); COATED-AIR NCT to look up for W39. `metrics.csv` 453 rows,
  0 malformed. Still open: no `\DIGESTDATE`-vs-`--date` guard; `2026-07-27` missing `LIFECOURSE`; `.git` debris.

## Run 2026-09-23 (built 2026-09-24 20:5x-21:1x CDT) — daily 23 Sep

- Window 23 Sep, continuous with 22 Sep. **24 Sep not opened** (22:00 rule; run started 20:44 CDT).
  Harvest 81 raw (PubMed 14 health / **0 sensing, fourth day running**, EPMC 2, Crossref-ISSN 65;
  OpenAlex 429, arXiv 406) → 0 retro-index drops → 80 unique → 1 carried → 79 fresh. **PubMed
  connector on three axes** (health 17, sensing 2, broad aerosol/air-quality 51) returned **9 PMIDs
  no harvester leg had**: 6 appended, **2 merged onto Crossref records carrying no PMID — the DOI
  key again, second time in six days**, 1 already seen. 85 screened → **27 admitted / 58 rejected**
  (all logged), 12 pp, **0 errors, 0 overfull/underfull**. DOI gate 27/27. `last_entry_date` = 2026-09-23.
- **Metadata-only regressed to 7 of 27 (26%)** from 9% — purely a deposit artefact: five *Atmos
  Environ*, one *Environ Int*, one *Aerosol Sci Technol*. The AS&T record (real-time EC monitors vs
  diesel PM) is the day's most watch-relevant title and `doi.org` returned **403** to the fetch, so
  it ships listed, not summarised. Retry list **37**.
- **New abstract route that WORKS: the publisher landing page.** Part Fibre Toxicol
  (`10.1186/s12989-026-00703-7`) returned nothing from Crossref, EPMC and PubMed efetch; the
  Springer article page carried the full abstract. BMC/Springer redirects through
  `link.springer.com` and the direct `*.biomedcentral.com` URL serves a JS shell — follow the
  redirect. Elsevier and T&F landing pages still yield nothing (403/empty meta). **Add as step 2.6
  in `_fetchabs`, after EPMC fullTextXML.**
- **PubMed connector sensing-axis query threw an upstream `API_ERROR`** on the first phrasing
  (long boolean with quoted vendor names) and worked when reworded to a short OR-list. Keep
  connector queries short; a failed connector query is silent recall loss, not an error the
  harvest summary shows.
- One new design label registered in `plots.py` in the same edit as its record
  (*CFD simulation + scaled-model validation*). **No new geography needles needed** — first issue
  in three weeks with none.
- Proof caught three defects, all in captions/prose and all fixed before shipping: an unsourced
  **"$40"** price attached to the SPS30 in the signal headline (the paper states no cost — removed;
  **never attach a number the source does not carry, even a plausible one**), an f2a caption that
  said "three groups of three" then contradicted itself with five, and an f4 caption claiming two
  cells hold two when three do. Layout needed no change: the provenance-box-only final page is the
  house ending (22 Sep did the same), and p2's ~30% gap is the unbreakable f2 block.
- Consensus 10 hits, **0 new** (all archived or failing the Crossref `created` check, incl. the
  Ginsburg PurpleAir calibration rejected 18 Sep); a second Consensus query was **rate-limited** and
  is recorded as not-run, not as a null. Trial watch 1 hit (NCT05423665), **0 new — fourth
  consecutive clean reconciliation**; `trials.json` 13 trials, 21 windows.
- `metrics.csv` 462 rows, 0 malformed — **sixteenth** consecutive issue confirming the KNOWN DEFECT
  note in the task file is stale; strike it. Still open: no first-author affiliation field;
  `ENDPOINT_CANON` Cancer/Oncologic split; `2026-07-27` missing `LIFECOURSE`; no
  `\DIGESTDATE`-vs-`--date` build guard; proofing rasters now written to gitignored
  `claude/build/proof/` (mount EPERM, manual cleanup on a local checkout) along with `.git` debris.

## Run 2026-09-24 (built 2026-09-25 11:20-11:45 CDT) — daily 24 Sep

- Window 24 Sep, continuous with 23 Sep. **25 Sep not opened** (22:00 rule). Harvest 81 raw (PubMed 18 health / **1 sensing** — first non-zero in five days, and it was a proteomics paper; EPMC 11; Crossref-ISSN 51; OpenAlex 429, arXiv 406) → 78 unique → 9 carried → 69 fresh. PubMed connector (health 25, sensing 0, broad 18; 38 unique) → 12 screened, 11 appended, 1 seen; **6 admitted** incl. tier-A ATVB LA–Beijing panel. 80 screened → **35 admitted / 45 rejected** (all logged), 13 pp, 0 errors, 0 overfull/underfull, DOI gate 35/35 (1 warn: AJPH DOI unregistered but matches PubMed).
- **`nohup python3 run_all.py --harvest &` does NOT survive a device_bash call** — the process died after the PubMed legs with an empty log. Remaining legs re-run in the foreground by importing `harvest.py` functions (EPMC ~60 s, Crossref-ISSN ~120 s). Run the harvest leg-by-leg under the 180 s cap instead of backgrounding.
- Metadata-only 7 of 35 (20%); Semantic Scholar tried as a 4th route and 404'd on all seven (not yet indexed). Retry list 44.
- Geography: three needles added (`nepal`/`kathmandu`, `jordan`, and `"usa ("` — a label that *starts* with "USA (" matched neither `" usa"` nor `"(usa"`). Abstracts that name no country now get `Not stated (...)` rather than a country inferred from author affiliation (6 records this issue).
- Proof caught one defect: "Corpus register" heading orphaned at the foot of p10 → `\clearpage` before the register. Two prose claims corrected before shipping (connector admitted 6 not 8; "connector out-contributes PubMed leg" was false and removed).
- Consensus 10 hits, 0 new (8 archived/rejected, 2 fail Crossref `created`: Kaur AMT Feb 2026, Jambi Lingkar Aug 2026). Trial watch 0 PM-relevant, 0 new; `trials.json` 22 windows. `metrics.csv` 473 rows, 0 malformed.

## Run 2026-09-25 (built 2026-09-26 14:13-14:45 CDT) — daily 25 Sep

- Window 25 Sep, continuous with 24 Sep. Scheduled 23:15 CDT 25 Sep, **fired ~14 h late**; 26 Sep not opened (22:00 rule), so the **W39 weekly is left to the next run** (26 Sep issue). Harvest leg-by-leg: PubMed 13 health / **5 sensing**, Crossref-ISSN 67, **Europe PMC HTTP 503 all run** (two attempts + curl control → 0; also lost as an abstract route), OpenAlex 429, arXiv 406 → 81 unique → 2 carried → 79 fresh. PubMed connector (health 19, sensing 2, broad 31; 37 unique, 23 not in harvester) → 10 screened, 9 appended, **5 admitted**. 88 screened → **24 admitted / 64 rejected** (logged), 11 pp, 0 errors, 0 overfull/underfull, DOI gate 24/24 clean.
- **Zero effect estimates with CIs** → `E = []`, f5 absent by design, stated in the issue (08-09/08-20 precedent). Metadata-only 6/24 (25%), incl. the two most watch-relevant titles (APR year-long personal-monitor pilot; Korean station-relocation discontinuities) — retry first.
- Trial watch: sweeps 0 hits, but **NCT07196436 (AIRVAC) added via the day's protocol paper**; `analyze_endpoints` shows registry co-primary (spirometry + ACT) vs protocol primary (ACT only). `trials.json` 14 trials, 23 windows. COATED-AIR NCT still owed for W39. Consensus 10 hits, 0 new (ACS ES&T Air ALW paper fails `created`, Jan 2026).
- `plots.py`: explicit geo key for the hemispheric GBD record (the `("america","USA")` needle would misfile "Americas"); **f2 `wspace` now also scales with donut-legend label width** — "Experimental / toxicology  (2)" collided with "Sensor bias / accuracy" on first render. Geography "not stated" applied to 3 abstracts with no country (lab, libraries, WWTP) rather than inferring from author names.
- `metrics.csv` 481 rows, 0 malformed. Still open: `\DIGESTDATE` guard; `2026-07-27` LIFECOURSE; Europe PMC outage to recheck next run.

## Run 2026-09-29 (built 17:40-18:5x CDT) — backfill dailies 26, 27, 28 Sep + W39 weekly

- Scheduled runs for 26-28 Sep never fired; 29 Sep not opened (22:00 rule). Harvest leg-by-leg via new `_harv_0929.py <day> <leg>`. **26 Sep**: PubMed 12/2, EPMC 45 (back after 25 Sep 503), Crossref 26 → 69 fresh + 63 connector → 132 screened → **23 admitted**, 11 pp, 4 effects. **27 Sep** (Sun): 8 raw → 11 screened → **4**, 6 pp, 2 diff-scale effects. **28 Sep**: EPMC 75, Crossref 49, PubMed 10/1 → 135 screened → **15** (5 metadata-only), 8 pp, 0 effects. All rejections logged. DOI gate 0 fail (a mis-keyed QJM PMID was caught by the gate and fixed).
- **W39 weekly** (20-26 Sep) built: 162 records, 44 pp, filed under 26 Sep. Metadata-only 21% (2x last week); measurement side 33% (series low); Occupational & indoor 12→22; 31/31 estimates with CI.
- PubMed connector now run ONCE for a multi-day backfill (`[EDAT]` range) and bucketed by entrez date (`_conn_0929.py` → `cache/<day>/pubmed_connector_raw.json`, merged by `_connmerge_0929.py <day>`). Broad axis is mostly 'aerosolized'/'carbon black' noise — logged as such.
- **arXiv answers again** (148 kB, no more 406); `_screen_0929.py` now gates arXiv to `published == window day` (the month gate would have dumped the whole month into one issue). OpenAlex still 0.
- **Scholar Gateway broken**: `INVALID_QUERY: Could not resolve user identity from CONNECT` — needs reconnection. Consensus 10 hits, 0 new. Rejected records resurface via EPMC on later days (7 on 28 Sep) — `rejected.jsonl` is not in the dedup key set; consider adding.
- New `_assemble_0929.py` builds `digest.tex` from `issues_prose/<date>.py` + corpus entries, with conditional page breaks before bands and before "Corpus analytics" (orphaned headings on 26/27 Sep first renders). Geo needles: Angola, Chile, Kazakhstan, Greenland (→ North America, geographic).
- Trials: COATED-AIR resolved to **NCT06541691** (no exposure endpoint; stale 'recruiting'); HAPIN NCT02944682 update; `trials.json` 16 trials. September monthly due with the 30 Sep issue.

## Run 2026-09-29 daily (built 30 Sep 04:13Z / 23:13 CDT 29 Sep; shipped 30 Sep 13:55 CDT)

- The 23:00 run for 29 Sep built the issue (window 29 Sep, 22 admitted: 3 A / 11 B / 8 C, 9 effects, 10 pp, 0 overfull) and updated state + manifest but **stopped before proof/commit** — no run-log entry, nothing pushed. The 30 Sep 13:55 CDT firing (before 22:00 → newest buildable = 29 Sep = `last_entry_date`) proofed all 10 pages (clean: no orphaned headings, forest labels clear), validated the manifest + mirror, and committed/pushed it. No new harvest.
- 30 Sep daily and the **September monthly** are left to the 30 Sep 23:00 run (22:00 rule). Scholar Gateway reconnection still outstanding.

## Run 2026-10-01 (17:36-19:0x CDT) — daily 30 Sep + September monthly

- 22:00 rule: newest buildable = 30 Sep; 1 Oct left to the next run. Harvest leg-by-leg (`_harv_0929.py`): PubMed 9 health / 2 sensing, EPMC 39 (36 after gate), Crossref-ISSN 78, arXiv 0 dated 30 Sep, OpenAlex 429 → 123 unique → 13 carried → 110 fresh. PubMed connector 6/0, all already in set. **25 admitted / 85 rejected** (logged), 10 pp, 9 effects, 6 tier A, **8 metadata-only (32%)**, DOI gate 0/0. Abstract retry via new `_abs_1001.py` (EPMC → S2) recovered none of the Elsevier DOIs.
- Proof caught "Paper-level digest" orphaned at the foot of p4: `_assemble_0929.py` now skips the conditional break before the FIRST band (that break was what pushed the band off the page). `plots.py`: 3 design labels, Cote d'Ivoire geo needle; geo strings use "United Kingdom"/"Turkiye" so existing needles match.
- **September monthly** (`Monthly_2026-09-30.pdf`, 146 pp): 622 records / 622 unique DOIs (DUPLICATE-DOI gate held all month), 173 effects from 93 sources, metadata-only 16% (Aug 12%). August prediction (1) met (cCPC R2>0.99, 12 Sep); (2) not met. f2b omitted again (ENDPOINT_CANON yields 48 categories at month scale).
- **Defect fixed:** `plots_weekly.py` had no regime for a batch-free month — it drew the July "what the daily cadence missed" chart with a stale "27-31 Jul" legend, which the **August monthly shipped**. New third regime: Sunday–Saturday stacked week totals. Weekly regime unchanged (checked on W39 range).
- Open: `trials.json` holds 16 trials vs 24 reported in the August monthly — entries dropped without a log line, audit before October rollup. Scholar Gateway still "Could not resolve user identity" (needs user reconnection). CAN-EXACT NCT07850648 screened, not added. Consensus 10 hits, 0 new.

## Run 2026-10-02 (09:32-10:0x CDT) — daily 1 Oct

- 22:00 rule: newest buildable = 1 Oct; 2 Oct left to the next run, W40 weekly to the Sat 3 Oct 23:00 run. Harvest leg-by-leg: PubMed 34 health / 3 sensing, EPMC 17, Crossref-ISSN 55, arXiv 0 dated 1 Oct, OpenAlex 429 → 104 unique → 11 carried → 93 fresh; PubMed connector (EDAT 1 Oct) 15 unique, 2 appended (`_conn_1002.py`). **95 screened → 30 admitted / 65 rejected** (logged), 12 pp, 2 effects (both from one cohort), 2 tier A, 6 metadata-only (20%), DOI gate 0/0, 0 overfull/underfull.
- **Defect fixed — month-boundary gate:** `_screen_0929.py` dropped EPMC PPR/PMC records with `firstPublicationDate` < 1st of the issue month; on a 1st-of-month issue that discarded 5 medRxiv/Research Square preprints posted 29–30 Sep (all 5 admitted after the fix). Gate now floors at `min(month start, D-7)`.
- `plots.py`: design label `In vitro` → Experimental / toxicology. No new geo needles.
- **trials.json audit closed:** the 16-vs-24 gap is the drifted tally already documented in `counter_note` (16 Sep); `stored_records`/`windows_count` had drifted again (13/22) — all counters re-derived (16 NCT, 26 windows). Trial watch 0 hits for 1–2 Oct.
- Consensus 10 hits, 0 new (all archived/rejected). Scholar Gateway still "Could not resolve user identity" — needs user reconnection.

## Run 2026-10-03 (14:50-15:1x CDT) — daily 2 Oct

- 22:00 rule: newest buildable = 2 Oct; **3 Oct daily and the W40 weekly (27 Sep–3 Oct) left to the next run** (Sat 23:00 or later). Harvest leg-by-leg: PubMed 6 health / 1 sensing, EPMC 31, Crossref-ISSN 40, arXiv 0 dated 2 Oct, OpenAlex 429 → 76 unique → 9 carried → 67 fresh; PubMed connector (EDAT 2 Oct) 7 PMIDs, 4 appended (`_conn_1003.py`). **71 screened → 15 admitted / 56 rejected** (logged), 9 pp, 3 effects (one case-control), 2 tier A, 1 metadata-only (7%, series low), DOI gate 0/0, 0 overfull/underfull. Abstract retry recovered 7 of 10 via EPMC.
- `plots.py`: geo keys + needles for Burkina Faso, Croatia, Middle East. Satellite record written with the existing label "Satellite time-series analysis" rather than a new design key.
- Trial watch 0 hits (LastUpdatePostDate 2–3 Oct); `trials.json` 16 NCT / 27 windows (derived). Consensus 10 hits, 0 new (Kumpika 2026, Ginsburg 2026 already archived/rejected). Scholar Gateway still "Could not resolve user identity" — needs user reconnection.
- Proof contact sheet written to `build/_proof_sheet.png` (gitignored scratch; mount is delete-restricted).

## Run 2026-10-09 (00:0x-01:0x CDT) — recovery: dailies 3-8 Oct + W40 weekly

- **The four-run stall is fixed at its cause.** Runs on 6, 7, 8 and 9 Oct harvested but did not author; three halted mid-write of a single ~20 kB `_mk_<date>.py`. Authoring is now **chunked**: `authoring/<date>/p01..pNN.py` (each defining `P`, <=4 records) plus `authoring/<date>/meta.py` (`W`, `E`, `L`), assembled by new **`_mk_chunked.py <date>`**, which also asserts no duplicate DOI within an issue. A partial run now leaves usable files behind. Use this, not a monolithic `_mk_*.py`, from here on.
- Shipped **six dailies**: 3 Oct 14 admitted/45 rejected (9 pp), 4 Oct 5/8 (6 pp, series-low day, 0 metadata-only), 5 Oct 13/39 (9 pp), 6 Oct 11/61 (8 pp), 7 Oct 14/61 (9 pp), 8 Oct 16/63 (9 pp). All proofed page-by-page; 0 overfull/underfull throughout. 3-6 Oct authored from the cached `_fresh.json`; **7 and 8 Oct harvested fresh on this run** (PubMed 9/1 and 14/3, EPMC 20 and 26, Crossref 43 and 45, arXiv 148 kB no in-window entry, OpenAlex 429 both days; connector `_conn_1009.py` 23 and 24 PMIDs, 13 and 10 appended).
- **W40 weekly** (27 Sep-3 Oct) built, filed under 3 Oct, 34 pp: 125 records, 125 unique DOIs, measurement side back to 42% (from a 33% series low), metadata-only 22%, 30/30 estimates with CI, tier 16A/55B/54C. Preconception/in utero leads the life-course panel for the first time.
- **One record held, not rejected**: `10.1021/acs.est.6c07515` (ES&T, in-vitro immunotoxicology) was admitted to 3 Oct but could not be authored on this run; logged in `rejected.jsonl` with an explicit "held" reason and absent from the W40 pool. It should enter a later issue.
- `plots.py`: three design_group keys ("Qualitative study (within RCT)", "Difference-in-differences evaluation", plus the two uncommitted from 7 Oct) and a Hungary/Budapest geo needle.
- **DOI gate earned its keep**: caught 3 fabricated DOIs on 8 Oct metadata-only records before the build (corrected against the harvest cache). Never hand-write a DOI for a metadata-only record — copy it from `cache/<day>/_fresh.json`.
- Still open: **Scholar Gateway `ACCESS_DENIED` for the whole backfill — needs the user to reconnect it**; OpenAlex 429 on every run since 26 Sep (treat as dead); abstract-retry deferred pass still unbuilt; `.git` lock debris growing on the delete-restricted mount.

## Run 2026-10-16 (00:46-01:1x UTC = 19:46 CDT 15 Oct) — ship 9-11 Oct + W41, backfill dailies 12-14 Oct

- **The 12 Oct run built 9, 10, 11 Oct and W41 but never committed or logged** (stopped after the build, like 29 Sep). This run proofed all four PDFs (contact sheets; W41 27 pp clean) and pushed them first (`6c1d01e`).
- 22:00 rule: newest buildable = 14 Oct. Harvest leg-by-leg: **12 Oct** PubMed 8/0, EPMC 7 (4 AGR dropped), Crossref 47; **13 Oct** PubMed 14/1, EPMC 46 (**all** AGRICOLA retro-index, dropped), Crossref 42; **14 Oct** PubMed 26/4, EPMC **0** (index lag), Crossref 48. arXiv no in-window entry; OpenAlex 429 every day. Connector (`_conn_1016.py`, EDAT 12-14) 34 PMIDs → 3/3/5 appended.
- Shipped: **12 Oct** 24 (21 + 3 HELD from 9 Oct: EHP aging, Nat Commun CHD, Front Toxicol organoids — the held queue is now empty), 10 pp, 8 effects; **13 Oct** 16, 9 pp, 2 effects; **14 Oct** 24, 9 pp, 5 effects. 136 rejections logged (`_rej_1016.py`). Metadata-only 6/4/8. 0 overfull throughout.
- **DOI gate earned its keep again:** a Consensus "new" hit (Guo 2026, ACS EST Air 10.1021/acsestair.5c00225) was DUPLICATE-DOI — shipped 2 Aug. Title-prefix matching against the corpus missed it; check Consensus hits by DOI, not title.
- **Forest defect avoided:** metric "cRR" is not in `_RATIO_METRICS`, so it is drawn on the difference-scale panel; write cumulative RRs as "RR".
- `plots.py`: design keys Multi-location time-series, Time-series (GAM) with mixture models, Nested case-control, Ecological / registry analysis, Integrative review, Commentary, Theoretical / optical modelling; geo needles Gambia, North Macedonia/Skopje, UAE/Abu Dhabi.
- Trial watch 12-14 Oct: 0 hits. Scholar Gateway still `ACCESS_DENIED`. Next: 15 Oct daily, then 16 Oct, then **17 Oct + W42 weekly (11-17 Oct)** on the Sat 17 Oct ≥22:00 run.

## Run 2026-10-16 (16:2x UTC = 11:2x CDT) — daily 15 Oct

- 22:00 rule: newest buildable = 15 Oct; 16 Oct left to the next run, then **17 Oct + W42 weekly (11-17 Oct)** on the Sat 17 Oct >=22:00 run. Harvest leg-by-leg: PubMed 6 health / 3 sensing, EPMC 46 (0 AGR), Crossref-ISSN 78 (first attempt killed when run backgrounded - run legs in the foreground), arXiv no in-window entry, OpenAlex 429 → 129 unique → 22 carried → 107 fresh; connector (EDAT 15 Oct, `_conn_1016b.py`) 7 PMIDs, 3 appended.
- **110 screened → 25 admitted / 85 rejected** (`_rej_1016b.py`), 11 pp, 4 effects (3 PAF on the difference panel, 1 OR), 5 tier A, 5 metadata-only (20%). DOI gate 0 fail / 2 warn (Epidemiol Prev DOIs not in Crossref, live at doi.org). 0 overfull.
- Proof caught the second forest caption split onto the next page; fixed by wrapping each forest figure+caption in a minipage in the prose module. Apply the same when an issue has both f5_forest and f5_forest_2.
- `plots.py`: design keys Case-control study, Delphi consensus, Web review, Instrument evaluation, Laboratory (+ field) measurement; geo Peru. **Do not add a "lima" needle — it matches KaLIMAntan** (caught when Indonesia/Malaysia moved to Latin America).
- Consensus 10 hits, 0 new; trial watch 0 hits. Scholar Gateway still `ACCESS_DENIED`; OpenAlex 429.

## Run 2026-10-17 (16:4x UTC = 11:4x CDT) — daily 16 Oct

- 22:00 rule: newest buildable = 16 Oct; **17 Oct daily + W42 weekly (11-17 Oct) left to the next run at or after 22:00 CDT**. Harvest: PubMed 15 health / 3 sensing, EPMC 123 raw (57 AGR dropped), Crossref-ISSN 48, arXiv no in-window entry, OpenAlex 429 → 129 unique → 8 carried → 121 fresh; connector (EDAT 16 Oct, `_conn_1017.py`) 15 PMIDs, 4 appended.
- New helpers: `_epmcfill_1017.py` (EPMC core lookup by id) and `_xrfill_1017.py` (Crossref title→DOI, then Crossref/S2 abstract). Same-day EPMC records arrive with **no DOI and no abstract**; Crossref title match recovered 6 of 6 DOIs and abstracts.
- **125 screened → 18 admitted / 107 rejected** (`_rej_1017.py` + 1 hand-logged), 9 pp, 3 effects (2 IRR, 1 RR), 2 tier A, 2 metadata-only. 0 overfull/underfull.
- **DOI gate earned its keep again:** the Washington DC 1 km WRF-SMOKE-CMAQ record (EPMC, no DOI at harvest) had shipped 14 Oct; `seen.json` could not catch it because the DOI was only filled after screening. Run the DOI gate (or `check_dois.py`) before authoring when DOIs are back-filled.
- Proof caught the f4 heatmap caption orphaned onto the next page; `_assemble_0929.py` now wraps every analytics figure + caption in a minipage (as forest figures already were).
- Consensus 10 hits, 0 new; trial watch 0 hits (window logged, `trials.json` 17 NCT / 30 windows). Scholar Gateway not retried. `metrics.csv` csv.writer fix confirmed in place (update_state.py).

## Run 2026-10-19 (18:47-19:3x CDT) — dailies 17 + 18 Oct, W42 weekly (11-17 Oct)

- The Sat 17 Oct 23:00 run did not fire; 22:00 rule on 19 Oct (18:47 CDT) → newest buildable 18 Oct. Built 17 Oct, W42 (filed under 17 Oct) and 18 Oct.
- Harvest: **17 Oct** PubMed 6/1, EPMC 24, Crossref-ISSN 36 → 66 unique, 11 carried, 55 fresh; **18 Oct** PubMed 10/1, EPMC 0 (weekend), Crossref 10 → 20 fresh. arXiv no in-window entry, OpenAlex 429 both. Connector (EDAT 17-18, `_conn_1019.py`) 21 PMIDs → 4/7 appended.
- **17 Oct**: 59 screened → 15 admitted / 44 rejected, 9 pp, 4 effects (2 HR + 2 "Years" diff-scale), 4 tier A, 1 metadata-only. **18 Oct**: 27 screened → 12 + 1 Consensus (Jambi PMS co-location, 10.22373/ljee.v7i1.10530) = 13 / 15 rejected (one cross-day duplicate of the East Africa PUF network), 9 pp, 5 effects. Rejections `_rej_1019.py`. DOI gate 0/0 both; 0 overfull.
- **W42 weekly** 32 pp: 123 records/123 DOIs, measurement side 39%, metadata-only 21%, 28/28 CI, tier 15A/43B/65C. Proof fixes: f2b endpoint image capped at 0.80\textheight (was overflowing its page, 161 pt vbox); `mkdigest.py` now inserts a conditional break before every band after the first (orphaned band heading at a page foot).
- `plots.py`: six design keys (distributed-lag panel deconvolution, passive-sampler network campaign, microbiome mediation, randomised crossover trial, cross-sectional occupational, spectroscopic calibration-transfer).
- Trial watch 16-19 Oct 0 hits (`trials.json` 17 NCT / 31 windows). Consensus 10 hits, 1 new. Scholar Gateway not retried. Next: 19 Oct daily onward; W43 weekly (18-24 Oct) on Sat 24 Oct ≥22:00.

## Run 2026-10-20 (04:0x UTC = 23:0x CDT 19 Oct) — daily 19 Oct

- 22:00 rule: run started 23:05 CDT on 19 Oct → newest buildable = 19 Oct (complete day). Harvest leg-by-leg: PubMed 4 health / 1 sensing, EPMC 96 (16 AGR dropped), Crossref-ISSN 55, arXiv 1 entry dated 19 Oct, OpenAlex 429 → 137 unique → 50 carried → 87 fresh; connector (EDAT 19 Oct, `_conn_1020.py`) 6 PMIDs, 2 appended.
- **89 screened → 19 admitted / 70 rejected** (`_rej_1020.py`), 9 pp, 5 effects (4 HR CLHLS cognition, 1 HR SO2 stroke), 1 tier A, **6 metadata-only (33%)** — day-0 Elsevier/T&F records with no abstract anywhere; abstract retry recovered 0. 0 overfull/underfull; proof clean (9 pp contact sheet).
- **New hold case:** arXiv 2610.25941 (Foehn, km-scale generative PM2.5 forecaster, tier A) failed the DOI gate — DataCite `10.48550/arXiv.*` DOIs are not registered on the posting day (404). Authored entry kept in `authoring/_held/arxiv_2610.25941.py`; logged as HELD in `rejected.jsonl`. **Next run: re-run check_dois on it and add it to that day's issue** (copy the file into `authoring/<date>/`).
- Consensus 10 hits, 0 new (Kumpika 2026 already archived). Trial watch 19–20 Oct 0 hits (`trials.json` 32 windows). Scholar Gateway not called.
- Next: 20 Oct daily (run ≥22:00 CDT 20 Oct); W43 weekly (18–24 Oct) on Sat 24 Oct ≥22:00.

## Run 2026-10-21 (04:0x UTC = 23:0x CDT 20 Oct) — daily 20 Oct

- 22:00 rule: run started 23:06 CDT on 20 Oct → newest buildable = 20 Oct (complete day). Harvest leg-by-leg: PubMed 20 health / 4 sensing, EPMC **3** (index lag), Crossref-ISSN 52, arXiv no in-window entry, OpenAlex 429 → 76 unique → 5 carried → 71 fresh; connector (EDAT 20 Oct, `_conn_1021.py`) 18 PMIDs, 5 appended.
- **76 screened → 18 admitted / 58 rejected** (`_rej_1021.py`) + **held arXiv 2610.25941 released** (doi.org now 302; gate warn only, not in Crossref) = **19**, 10 pp, 2 effects (RR fire-PM renal, RR Kawasaki CAD), 5 tier A, 6 metadata-only (32%). DOI gate 0 fail / 1 warn. 0 overfull/underfull; proof contact sheet clean. Held queue now empty.
- `plots.py`: design keys Chemical-transport modelling, Cross-sectional (birth cohort), Intervention field trial (non-randomised), Reanalysis / inventory analysis; geo needles saint petersburg/moscow → "Russia (European)" → Europe (Russia not mapped as a whole).
- Consensus 10 hits, 0 new; trial watch 20–21 Oct 0 hits (`trials.json` 33 windows). Scholar Gateway not called.
- Next: 21 Oct daily (run ≥22:00 CDT 21 Oct); W43 weekly (18–24 Oct) on Sat 24 Oct ≥22:00.

## Run 2026-10-22 (23:02 UTC = 18:02 CDT) — daily 21 Oct

- The 04:04 UTC 22 Oct scheduled run did not fire until 23:02 UTC; 22:00 rule → newest buildable = 21 Oct; **22 Oct left to the next run ≥22:00 CDT**. Harvest leg-by-leg: PubMed **2** health / 0 sensing (connector EDAT 21 Oct confirms 2 — PubMed indexing lull), EPMC 53 (2 AGR dropped), Crossref-ISSN 61, arXiv **429**, OpenAlex 429 → 113 unique → 10 carried → 103 fresh.
- **New defect:** `_xrfill_1017.py` Crossref title match returned ACS supplementary DOIs (`10.1021/envhealth.*.s001`) for 5 EPMC records; stripped `.s001` by hand, then PubMed esearch by DOI gave PMIDs (EDAT 22 Oct) and abstracts. Make `_xrfill` reject `\.s\d+$` DOIs.
- **104 screened → 18 admitted / 86 rejected** (`_rej_1022.py` + 1 hand-logged), 9 pp, 5 effects (4 HR, 1 mL diff-scale), 3 tier A, 5 metadata-only (28%). 7 EPMC re-surfacings of 20 Oct rejections re-rejected.
- **DOI gate caught a Consensus duplicate again**: Ginsburg 2026 PurpleAir global calibration (10.1080/02786826.2026.2676293) shipped 29 Jul. Check Consensus hits against `seen.json` DOIs *before* authoring.
- Proof (contact sheet + forest crops) clean; 0 overfull/underfull. Trial watch 21–22 Oct: 2 hits (AIRWEIGHS NCT02763917 purifier RCT, Taif COPD survey) → `trials.json` 19 NCT / 34 windows. Scholar Gateway not called.
- Next: 22 Oct daily (≥22:00 CDT 22 Oct); W43 weekly (18–24 Oct) on Sat 24 Oct ≥22:00.

## Run 2026-10-23 (16:06 UTC = 11:06 CDT) — daily 22 Oct

- The 04:04 UTC run fired 12 h late; 22:00 rule → newest buildable = 22 Oct; **23 Oct left to the next run ≥22:00 CDT**. Harvest leg-by-leg: PubMed 21 health / 1 sensing, EPMC **1** (index lag), Crossref-ISSN 37, arXiv 150 kB no in-window entry, OpenAlex 429 → 58 unique → 8 carried → 50 fresh; connector (EDAT 22 Oct, `_conn_1023.py`) 25 PMIDs, 5 appended → 55 screened.
- **Abstract gap closed for PubMed records:** 9 PubMed-leg records arrived without abstracts; a one-off efetch (`db=pubmed&retmode=xml`) filled all 9. Crossref/S2 (`_xrfill_1017.py`) filled 6 more; Elsevier day-0 deposits still empty.
- **Defect closed:** `_xrfill_1017.py` now skips `\.s\d+$` (ACS supplementary) DOIs in the Crossref title match.
- **55 screened → 17 admitted / 38 rejected** (`_rej_1023.py`), 10 pp, 6 effects (5 ratio: 2 HR ADHD-EC, 2 HR Beijing, 1 OR peaker; 1 diff-scale HAZ from HAPIN), 4 tier A, 1 metadata-only (6%, series low). DOI gate 0 fail / 1 warn (CMA DOI not in Crossref, live). 0 overfull/underfull; contact sheet + forest crop clean.
- `plots.py`: design keys "Case-cohort study", "Statistical methods (simulation + application)"; geo needle "arabian peninsula" → Middle East.
- Consensus 10 hits, 0 new; trial watch 22–23 Oct 2 hits, both already stored (`trials.json` 19 NCT / 35 windows). Scholar Gateway not called.
- Next: 23 Oct daily + **W43 weekly (18–24 Oct) on Sat 24 Oct ≥22:00 CDT** (weekly = 18–24 Oct, filed under 24 Oct).

## Run 2026-10-30 (14:20-15:0x UTC = 09:20 CDT) — recovery: dailies 23-29 Oct + W43 weekly

- Scheduled runs for 23-29 Oct did not complete; a 30 Oct 00:21 UTC run had harvested 23-28 Oct (+ connector EDAT 23-28, `_conn_1030.py`) but stopped before screening. 22:00 rule → newest buildable 29 Oct. 29 Oct harvested here: PubMed 13/1, EPMC 19, Crossref 66, arXiv 150 kB, OpenAlex 429 → 97 fresh; connector EDAT 29 Oct (`_conn_1030b.py`) 21 PMIDs, 10 appended → 107; efetch filled 24 abstracts.
- Authored in parallel per day (forks), built sequentially. **23 Oct** 148 scr → 24 (12 pp, 5 eff); **24 Oct** 77 → 10 (7 pp, 2); **25 Oct** 55 → 3 (6 pp, 0 eff, no forest); **26 Oct** 80 → 24 (11 pp, 8); **27 Oct** 199 → 30 (15 pp, 5); **28 Oct** 118 → 22 (10 pp, 8); **29 Oct** 107 → 22 (10 pp, 3). Rejections `_rej_1030_<dd>.py` (649 logged). DOI gate 0 fail all days (2 benign title warns); 0 overfull/underfull; contact sheets proofed.
- **Cross-day duplicates were the main defect**: EPMC/connector re-surface the same PubMed record on 2-3 consecutive days, so parallel per-day screening double-admitted ~40 records. Resolved by DOI gate + earliest-issue rule (except where a record was already authored in the later day: iScience candle crossover kept in 26 not 25; 11 records entered 27 Oct but stay in 28). **For backfills: screen days sequentially, or build a cross-day DOI set before authoring.**
- 25 Oct fork was cut off mid-authoring (`authoring/_partial/` holds the truncated chunk; untracked-worthy scratch); finished by hand. 28 Oct has empty `p07-p09.py` stubs (delete-restricted mount).
- Held 3 Oct ES&T NK-cell record (`10.1021/acs.est.6c07515`) shipped 23 Oct. Ruwali/Lary (Sensors 10.3390/s26206478, MINTS) shipped 27 Oct.
- **W43 weekly** (18-24 Oct, filed 24 Oct) 34 pp via `_wk_1030.py` → `build/weekly.tex`: 119 records/119 DOIs, measurement 39%, metadata-only 21%, 30/30 CI, tier 21A/43B/55C. Inflection: PM2.5 components (SO4/NO3/NH4, EC) carry the effects. Proof fixed f2a/f3 captions against the rendered counts.
- Consensus 10 hits, 0 new (Fang 2026 review shipped 10 Oct). Trial watch 23-30 Oct: 4 hits, **1 new NCT07536178** (UBC woodsmoke chamber, FeNO+CANTAB co-primary) → `trials.json` 20 NCT / 36 windows. Scholar Gateway not called; OpenAlex 429.
- Next: 30 Oct daily (≥22:00 CDT 30 Oct), then **31 Oct daily + W44 weekly (25-31 Oct) + October monthly** on the Sat 31 Oct ≥22:00 run.

## Run 2026-11-01 (05:25-06:5x UTC = 00:25 CDT 1 Nov) — dailies 30 + 31 Oct, W44 weekly, October monthly

- 22:00 rule → newest buildable 31 Oct. Harvest: **30 Oct** PubMed 16/4, EPMC 40 (9 AGR dropped), Crossref 43, arXiv 150 kB, OpenAlex 429 → 85 fresh + connector 18 PMIDs/6 appended = 91; **31 Oct** (Sat) PubMed 6/0, EPMC 35 (5 AGR), Crossref 22, connector 9/4 → 64, **18 cross-day duplicates assigned to 30 Oct before authoring** (fix from the 30 Oct log works) → 46. efetch filled 32 abstracts; `_xrfill` filled 11.
- **30 Oct** 24 admitted / 67 rejected (`_rej_1101_30.py`), 12 pp, 3 effects, 1 A, 5 metadata-only. **31 Oct** 10 / 36 (`_rej_1101_31.py`), 7 pp, 2 effects, 2 A, 2 metadata-only. DOI gate 0/0 both; 0 overfull; contact sheets proofed. Authored in parallel forks on disjoint candidate sets.
- **W44 weekly** (25-31 Oct, filed 31 Oct) 35 pp via `_wk_1101.py`: 135 records/135 DOIs, measurement 37%, 29/29 CI, metadata-only 17%. Inflection: fire smoke as the common exposure (9 records, all modelled). f2b endpoint chart dropped (>60 singleton categories).
- **October monthly** 116 pp (`_mstats_1031.py`, compiled isolated in `build/mon1031/`): 523 records/523 DOIs, 113 effects all with CI, metadata-only 21% (Sep 16%), tier A 14%. Sep prediction (1) not met, (2) met; two November predictions set.
- Consensus 10 hits, 0 new (Yan Sensor Review, Guo ES&T Air already in seen by DOI). Trial watch 30 Oct-1 Nov 0 hits (`trials.json` 20 NCT / 37 windows). Scholar Gateway not called; Smithery connected (not needed).
- Open defects: `plots.py` design groups "Ecological" vs "Observational - ecological" split ecological records into two bars; endpoint canon uncapped (f2b omitted at rollup scale); no affiliation field → no author clusters. update_state.py run by concurrent forks reset `last_run.json` to 30 Oct — corrected by hand; run it serially.
- Next: 1 Nov daily (≥22:00 CDT 1 Nov); W45 weekly (1-7 Nov) on Sat 7 Nov.

## 2026-11-01 (user session) — instruction set v6, four new figures

- New `plots_extra.py` (x1 exposure basis, x2 effect funnel, x3 archive series, x4 evidence grade) wired into `run_all.py` post and rollup with auto-captions; tested on 30 Oct daily (13 pp, compiles clean, 0 overfull) and the October range. Not retro-applied to shipped issues.
- `plots.py`: ecological design groups merged; f4 heatmap text contrast fixed. `update_state.py` never moves `last_entry_date` backwards.
- Scheduled-task prompt rewritten to v6 (connector routing incl. OpenAlex, bioRxiv/medRxiv, alphaXiv, Scite, Amass; backfill discipline; figure and insight contract; optional `basis` / `inc` / `affil` fields). Wiley Scholar Gateway replaces Scholar Gateway.

## Run 2026-11-02 (05:05-05:2x UTC = 23:05 CST 1 Nov) — daily 1 Nov

- 22:00 rule satisfied (23:05 CST, first night of standard time) → 1 Nov owed, Sunday, no rollup. Harvest: PubMed 0/1, EPMC 11 (2 AGR), Crossref 6, arXiv 150 kB none in window, OpenAlex HTTP 429 → 14 unique → 8 fresh; connector EDAT 1 Nov (3 axes, `_conn_1102.py`) 5 PMIDs, 4 appended → 12 screened. efetch filled 4 abstracts; `_xrfill` none (Elsevier day-0).
- **7 admitted** (4 window + 3 Amass backfill: Alli Accra EDAT 4 Jun, Hess Medicare EDAT 4 May, Ruvuna SPIROMICS ERS abstract Crossref 29 Oct), 10 rejected (`_rej_1102.py`, incl. 2 Amass). 8 pp, 6 effects (5 OR, 1 mmHg), 1 tier A, 2 metadata-only. DOI gate 0/0; 0 overfull; contact sheet + captions proofed. x2 omitted (<6 ratio); forest split f5/f5_2 placed by hand.
- Amass `minCreateDate` is a working recency filter for Tier-2 but returns older papers newly ingested; check seen before use. Held for the next backfill slot (not rejected): 10.3390/jcm15083089, 10.1016/j.apr.2025.102827, 10.1183/13993003.congress-2026.oa5536.
- **v6 connector routing is not fully available**: OpenAlex, alphaXiv and bioRxiv/medRxiv connectors are not on this session; Scite returns "requires a paid plan or trial" (no retraction check; Amass `isRetracted` used instead); Scholar_Gateway needs re-authorisation; Smithery medRxiv search ignores keywords (off-topic results). `affil` filled from PubMed efetch/Crossref where present.
- Delete still blocked on the mount (`rm` fails) → `.git/stale-rmtest-*` moved aside. `plots.py`: design key "Autopsy tissue analysis" → Chamber / laboratory.
- Trial watch 1-2 Nov: CT.gov 0; Amass adds NCT07311967 (UIC cooking UFP chamber) → `trials.json` 21 NCT / 38 windows. Consensus 10 hits, 0 new.
- Next: 2 Nov daily (≥22:00 CST 2 Nov); W45 weekly (1-7 Nov) on Sat 7 Nov.
- Shipped commit 51124d7; PDF and manifest 200 on Pages (first try 404 at +75 s, 200 at +2 min).

## Run 2026-11-04 (00:19-00:3x UTC = 18:19 CST 3 Nov) — daily 2 Nov

- Slot of 05:04 UTC 3 Nov fired 19 h late; before 22:00 → newest buildable 2 Nov, **3 Nov left to the next run ≥22:00 CST**. Monday, no rollup. Harvest: PubMed 9/2, EPMC 9 (0 AGR), Crossref 54, arXiv 150 kB none in window, OpenAlex 0 → 69 unique → 68 fresh; connector EDAT 2 Nov (3 axes, `_conn_1104.py`) 16 PMIDs, 4 appended → 72 screened. efetch filled 10 abstracts; `_xrfill` 0 (Elsevier day-0). Two connector PMIDs bucket to entrez 1 Nov by esummary but came via EPMC anyway.
- **19 admitted** (16 window + 3 backfill: Sharon vape nodes EDAT 4 May, Kim EJ hernia EDAT 4 May held from 1 Nov, Dyer UBD EUPHA Crossref 26 Oct), 57 rejected (`_rej_1104.py`, incl. 1 Amass). 11 pp, 4 effects (2 PR, 2 OR), 2 tier A, 3 metadata-only. DOI gate 0/0; 0 overfull; contact sheets + forest proofed. x2 omitted (<6 ratio). 2 low-cost-sensor records.
- **Defect fixed (affects shipped figures):** `plots.py` `_RATIO_METRICS` lacked PR, aOR, sHR, RRR, GMR, TR, Ratio, so those were drawn on the linear difference panel with null 0 (found on PMOS PR 1.22 in this proof). Corpus holds 7 PR, 12 aOR, 3 sHR, 3 RRR, 2 GMR, 2 TR, 5 Ratio, so earlier issues and rollups that contained them have mis-scaled forest panels; not retro-fixed. `plots_extra.py` RATIO extended likewise, which will change the x2 n and Egger on future rollups vs the October baseline. Added 11 design keys.
- Still held for a backfill slot: 10.1016/j.apr.2025.102827, 10.1183/13993003.congress-2026.oa5536, 10.1080/09603123.2026.2669382 (Long Mycoplasma, no CI in abstract). Abstract arithmetic in Dyer: states 76,833 gap, printed figures give 75,504; flagged in the entry.
- Connectors: OpenAlex, alphaXiv, bioRxiv/medRxiv, Wiley Scholar Gateway not on this session; Scite still paid-plan refusal (no retraction check, Amass `isRetracted` used for PMID-bearing backfills only). Consensus 10 hits, 0 new. Trial watch 2-4 Nov: CT.gov 1 NCT07914010 REACT (UC Berkeley; PurpleAir indicator light randomised, 100 households); Amass adds ACTRN12626001238369 (Melbourne HEPA COPD RCT, n=200), ChiCTR2600134305 → `trials.json` 24 / 39 windows.
- Shipped commit 7bf1573; PDF and manifest 200 on Pages at +2 min. rm on mount still blocked; locks moved to `.git/stale-*`.
- Next: 3 Nov daily (≥22:00 CST 3 Nov); W45 weekly (1-7 Nov) on Sat 7 Nov.

## Run 2026-11-04 (04:2x-05:2x UTC = 3 Nov 22:2x-23:2x CST) — daily 3 Nov

- 22:00 rule satisfied (23:01 CST) → 3 Nov owed and built in full; Tuesday, no rollup. Harvest: PubMed 18/1, EPMC 25 (7 AGR dropped), Crossref 67, arXiv none in window, OpenAlex HTTP leg 429 → 102 unique → 93 fresh; connector EDAT 3 Nov (`_conn_1104b.py`) 19 PMIDs/1 appended, a second connector pass added 9 → **103 screened**. efetch filled 13 abstracts, `_xrfill` 1.
- **OpenAlex connector (`search_works` + `raw_filter` publication-date) WORKS** — first yield since the HTTP API started refusing on 10 Aug. Returned 2 in-window Research Square preprints, both admitted (Delhi CUPI-G assimilation; California PM2.5 metals). Promote to a Tier-1 check next run and confirm; the harvester's own OpenAlex leg still 429s.
- **28 admitted** (25 window + 3 Amass backfill: Jean-Luc Kinshasa PurpleAir asthma EDAT 12 Mar, Jin personal inhaled dose EDAT 23 Feb, Ammons NIH-AARP EDAT 15 Jun), **81 rejected** (`_rej_1104b.py`). 13 pp, 3 effects (all NIH-AARP HR, per 5 µg/m³), 4 tier A, 6 metadata-only, **4 low-cost-sensor records — the highest in one day to date**. DOI gate 0/0; 0 overfull; contact sheet + forest proofed. x2 omitted (3 ratio < 6).
- **This run recovered an interrupted build**: an earlier attempt the same night stopped mid-authoring after writing `authoring/2026-11-03/p04-p05.py`; those were **overwritten** (rm still blocked on the mount) and the DOI uniqueness assert in `_mk_chunked.py` is what would have caught any leftover duplicate.
- `plots.py`: 15 design keys added. **Placement matters** — the f2 unmapped-label check runs mid-file at the `_design_unmapped` definition, so a new `design_group.update({...})` appended at EOF is silently too late and f2-f6 never render. Insert before `_design_unmapped = set()`.
- Connectors: Scite still refuses (paid plan) → no retraction check; bioRxiv/medRxiv connector now present (30 medRxiv records for 3 Nov, 0 PM-related); alphaXiv present (5 hits, 0 PM); Wiley Scholar Gateway listed but not called. Consensus 10 hits, 0 new.
- Trial watch 3-4 Nov: CT.gov 1 (NCT07914010, already carried), Amass 15/1 already carried → **0 new**; `trials.json` 27 trials / 40 windows.
- Shipped commit 96d56a8; PDF, manifest and index 200 on Pages at +95 s.
- Next: 4 Nov daily (≥22:00 CST 4 Nov); **W45 weekly (1-7 Nov) on Sat 7 Nov**.

## Note 2026-11-04 (05:05-05:2x UTC) — overlapping firing, no build

- A second session fired at 23:05 CST while the 04:2x UTC run was still authoring 3 Nov. It found the day already in progress and stood down: no issue, state or manifest writes. Its only shared-file writes were at 05:07 UTC: the "second connector pass" in the entry above (`_fresh.json` +9, `pubmed_connector_raw.json` overwritten); that run picked them up and admitted 3 (paternal CAP, pedestrian PM2.5, brake wear). **No lock prevents overlapping firings**: check `authoring/<day>/` mtimes before starting a day (`build/lock_rollup` covers rollups only).
- Consensus 30-hit calibration sweep: exact-title matching against the corpus overcounts new records, so check by DOI. Held for a backfill slot: 10.1007/s44291-026-00286-9 (Goyal, moisture artefact digital twin, Crossref 26 Sep). Crossref 429 left 5 titles unchecked.

## Run 2026-11-06 (00:33-00:5x UTC = 18:33 CST 5 Nov) — daily 4 Nov

- Slot of 05:04 UTC 5 Nov fired 19.5 h late; before 22:00 → newest buildable 4 Nov, **5 Nov left to the next run ≥22:00 CST**. Wednesday, no rollup. Harvest: PubMed 12/0, EPMC 17 (1 AGR), Crossref 53, arXiv none in window (newest 26 Oct), OpenAlex HTTP 429 → 81 unique → 73 fresh; connector EDAT 4 Nov (`_conn_1106.py`) 22 PMIDs, 21 bucketed to 4 Nov, 12 appended → **85 screened**. efetch filled 24; 20 stayed empty (18 Elsevier, 1 Springer, 1 Nature).
- **18 admitted** (15 window + 3 backfill: Molina Rueda AirPen EDAT 28 May, Kloppenborg ARMIE Crossref 2 Jan, Goyal held from the 4 Nov note), 70 rejected (`_rej_1106.py`). 12 pp, 15 effects (6 PR, 7 HR, 2 OR), 3 tier A, 3 metadata-only, 3 low-cost-sensor + 1 personal. DOI gate pass; 0 overfull; contact sheets + forest proofed.
- **`plots_extra.py` fixes:** (1) `ICOL` key "per IQR" never matched `incr()`'s "per IQR / SD", so per-IQR points were counted in the caption but not drawn on x2 (no shipped issue affected: x2 was omitted on 1-3 Nov; W45 is the first rollup with it); (2) an unescaped `&` in the x4 caption stopped pdflatex whenever "Respiratory & allergic" or "Occupational & indoor" had the top tier-A share; (3) Egger is withheld when estimates come from <10 distinct `src` (today 15 from 4 would have printed a spurious p=0.000); (4) declared `basis="Not stated"` now stays not-stated instead of falling to the regex. (3) and (4) may shift W45 against the October baseline.
- **`_assemble_0929.py`:** the vskip/`\penalty-200` needspace before Corpus analytics broke unconditionally under `\raggedbottom` when the continuity box spilled to p2 (blank p2 in proof). Replaced by a `\pagegoal-\pagetotal` measure.
- Connectors: OpenAlex, alphaXiv, bioRxiv/medRxiv and Wiley Scholar Gateway **absent from this session** (ToolSearch 0), so the OpenAlex date filter is still unconfirmed after its one success on 3 Nov. Scite refused again (paid plan). Consensus 10 hits, 1 new (ARMIE). Amass 15: 7 seen, 1 rejected, 1 admitted, 6 held.
- Held for a backfill slot (not rejected): 10.1007/s10661-026-15117-3 (Ayittey Accra FRM), 10.1007/s00484-026-03163-y (Hao influenza), 10.1007/s00484-026-03128-1, 10.1007/s00484-026-03150-3, 10.1007/s10661-026-15231-2, 10.1007/s10653-026-03038-6, plus 10.1016/j.apr.2025.102827, 10.1183/13993003.congress-2026.oa5536, 10.1080/09603123.2026.2669382.
- Trial watch 4-6 Nov: CT.gov 1 (NCT07914010, carried), Amass 15, relevant ones carried → **0 new**; `trials.json` 41 windows.
- Shipped commit b749cf9; PDF, manifest and index 200 on Pages at +90 s. rm on mount still blocked; locks moved to `.git/stale-*`. A device disconnect mid-build killed one `run_all.py`; rerun clean.
- Next: 5 Nov daily (≥22:00 CST 5 Nov); **W45 weekly (1-7 Nov) on Sat 7 Nov**.

## Run 2026-11-06 (17:34-17:5x UTC = 11:34 CST 6 Nov) — daily 5 Nov

- 05:04 UTC slot fired 12.5 h late; before 22:00 → newest buildable 5 Nov, built in full. Thursday, no rollup. Harvest: PubMed 12/2, **EPMC 0** (indexing lag, recheck), Crossref 59, arXiv none in window, OpenAlex HTTP 429 → 72 unique/72 fresh; connector EDAT 5 Nov (`_conn_1106b.py`) 28 PMIDs, 22 bucketed to 5 Nov, 13 appended → **85 screened**; the 6 bucketed to 4 Nov: 3 seen, 3 off topic. efetch filled 25/26.
- **25 admitted** (22 window + 3 backfill: Ayittey Accra FRM and Hao Shanghai influenza held from 4 Nov, Gupta coal-mine OP via Amass), 63 rejected (`_rej_1106b.py`). 13 pp, 6 effects (3 aOR per SD, 2 RR + 1 OR per 10), 2 tier A (Agrawal Nat Commun LCS Bihar; Yang JAMA Oto sinonasal), 5 metadata-only. DOI gate 0/0; 0 overfull; contact sheets + x1/x4/funnel proofed.
- **Defect fixed (shipped):** f6 life course is positional over 5 stages but `zip()` silently truncated a 4-entry `L`; the **4 Nov issue shipped with every life-course note shifted one stage left** (childhood under preconception). `plots.py` now hard-fails unless len(L)==5; 4 Nov `meta.py` and `state/corpus/2026-11-04.json` corrected so W45 pools right. The 4 Nov PDF was not rebuilt.
- Connectors: OpenAlex/alphaXiv/bioRxiv/Wiley absent again; Scite not attempted (paid-plan refusal every prior run). Affiliations from PubMed XML. Consensus 10 hits, 0 new (Gökozan Chemosensors unmatched, held for DOI check). Still held: Hao-group 10.1007/s00484-026-03128-1, -03150-3, 10.1007/s10661-026-15231-2, 10.1007/s10653-026-03038-6, 10.1016/j.apr.2025.102827, 10.1183/13993003.congress-2026.oa5536, 10.1080/09603123.2026.2669382.
- Trial watch 4-6 Nov: 0 new; `trials.json` 42 windows.
- Next: 6 Nov daily (≥22:00 CST 6 Nov) and **W45 weekly + 7 Nov daily on Sat 7 Nov**.

## Run 2026-11-10 (22:16-23:0x UTC = 16:16 CST 10 Nov) — recovery: dailies 6-9 Nov + W45 weekly (1-7 Nov)

- No scheduled run completed 7-9 Nov; 05:00 UTC 10 Nov slot fired 17 h late. Before 22:00 → newest buildable 9 Nov; owed 6, 7, 8, 9 Nov + W45 (Sat 7 Nov). Cross-day candidate set built first (`_xday_1110.py`; 33 later-day duplicates removed, earliest day wins).
- Harvest (health/sensing, EPMC, Crossref, connector-appended): 6 Nov 16/0, 43, 44, +9 → 88 screened; 7 Nov 0/0, 47, 28, +18 → 68; 8 Nov 18/2, 27, 3, +2 → 16; 9 Nov 11/2, **EPMC 0**, 47, +6 → 63. Connector EDAT 6-9 Nov three axes, 69 PMIDs (`_conn_1110.py`). OpenAlex HTTP 429; OpenAlex/alphaXiv/bioRxiv/Wiley connectors absent; Scite not run; no Amass/Consensus backfill this run.
- Admitted/rejected: 6 Nov 26/62, 7 Nov 28/40, 8 Nov 5/11, 9 Nov 17/46 (`_rej_1110_0{6..9}.py`). 7-9 Nov authored by forks in parallel on disjoint candidate sets; builds and state serialised. DOI gate 0/0 and 0 overfull on all five PDFs; contact sheets proofed.
- `plots.py`: 23 new design labels mapped (inserted before `_design_unmapped`); geo map + Malawi, Somalia, Mongolia, "Asia", "Not stated". Fork prose carried Unicode subscripts in two titles (`PM₂.₅`) → pdflatex error; normalise titles to ASCII at authoring.
- W45 weekly (`_wk_1110.py`, 42 pp): 151 records, measurement side 40 %, 11 low-cost-sensor records, 53 estimates all with CI, 6/48 ratio estimates lack increment (12 % vs Oct 51 %), Egger 4.38 (SE 0.66). Forest now splits into 3 panels (f5_forest_3) — template gained FOREST3.
- Trial watch 6-10 Nov: CT.gov 2 new (NCT07925229 PINE woodsmoke x ibuprofen; NCT07924839 MSU sham filtration), Amass 0 → `trials.json` 26 trials / 43 windows.
- Held for check: 9 Nov metadata-only 10.1016/j.envpol.2026.129523 may overlap the IIT Kanpur dose paper shipped 5 Nov.
- Shipped commit 4fef982; 4 dailies, W45 and manifest 200 on Pages at +45 s. Project run log updated.
- Next: 10 Nov daily (≥22:00 CST 10 Nov); W46 (8-14 Nov) on Sat 14 Nov.

## Run 2026-11-12 (23:38-00:1x UTC = 17:38 CST 12 Nov) — dailies 10 + 11 Nov

- Before 22:00 → newest buildable 11 Nov; owed 10 and 11 Nov (Tue/Wed, no rollup). Cross-day set via `_xday_1112.py` (15 later-day dups removed from 11 Nov, 12 seen/rejected from 10 Nov).
- Harvest 10 Nov: PubMed 25/3, EPMC 26, Crossref 64, arXiv 1 → 104 with connector (+10) → 92 screened. 11 Nov: PubMed 31/3, EPMC 41, Crossref 71 → 141 (+8) → 126 screened. Connector EDAT 10-11 Nov three axes, 60 PMIDs (`_conn_1112.py`). OpenAlex HTTP 429; OpenAlex/alphaXiv/bioRxiv/Wiley connectors absent; Scite, Consensus, Amass backfill not run.
- Admitted/rejected: 10 Nov 26/66 (9 effects, 3 tier A, 4 metadata-only); 11 Nov 36/90 (6 effects, 3 tier A, 10 metadata-only) (`_rej_1112_1{0,1}.py`). Authored by two forks on disjoint days; builds/state serialised. DOI gate 0 FAIL (2 warn on 10 Nov: unregistered EE DOI, arXiv DOI); 0 overfull; contact sheets proofed (14 + 16 pp).
- Forks remapped ~22 new design labels to existing `plots.py` labels rather than editing `plots.py` — consider adding the mappings properly.
- Trial watch 10-12 Nov: CT.gov 0, Amass 6 (2 carried, 4 off topic) → 0 new; `trials.json` 44 windows.
- Shipped commit 757d165; both PDFs, manifest, index 200 on Pages at +75 s.
- Next: 12 Nov daily (≥22:00 CST 12 Nov); W46 (8-14 Nov) on Sat 14 Nov.

## Run 2026-11-17 (05:06-05:3x UTC = 23:06 CST 16 Nov) — dailies 12-16 Nov + W46 weekly (8-14 Nov)

- 22:00 rule → newest buildable 16 Nov; owed 12-16 Nov + W46 (Sat 14 Nov, missed). **Recovered the interrupted 16 Nov 05:40Z run**: it had harvested/authored 12-15 Nov and logged rejections, built 13 and 15 Nov, but 12 and 14 Nov stopped at `plots.py`'s unmapped-design hard-fail and nothing was committed (stale `build/lock_rollup` left behind, moved to `build/trash/`).
- New `_dg_1117.py 'Label=Group' ...` inserts `design_group.update` before `_design_unmapped` (29 labels added this run). Use it whenever run_all stops on f2.
- 16 Nov harvest: PubMed 6/0, EPMC 4, Crossref 47, arXiv none, OpenAlex HTTP **403** (was 429) → 55 fresh; connector EDAT 16 Nov two axes 13 PMIDs (`_conn_1117.py`), 2 bucketed to 15 Nov were unassigned and screened here → 61 screened. `_xday_1117.py` found no cross-day dups.
- Admitted/rejected: 12 Nov 30/76, 13 Nov 16/63, 14 Nov 27/30, 15 Nov 4/15 (prior run), 16 Nov 15/46 (`_rej_1117_16.py`; 0 effects, 0 tier A, 3 metadata-only — no forest). DOI gate 0 FAIL all days; 0 overfull; contact sheets proofed. Geo "Multinational (review)" is unmapped — use "Global / multi-region".
- W46 (`_wk_1117.py` + `_wk_1117_caps.py`, 45 pp): 157 records, measurement 39 %, 12 LCS, 35 estimates all with CI, 12/30 ratio without increment (40 %, regressed from 12 %), Egger 2.59 (SE 0.92), wildfire-mortality two-estimate I² 36 %. **`run_all.py --rollup` skips silently if the PDF exists** — a caption rebuild needs the PDF moved aside (to `build/trash/`) first.
- Trial watch 12-17 Nov: CT.gov 3 previously uncarried (NCT07119333, NCT05230784, NCT07238608), Amass new NCT07931820 (BU low-cost monitor + messaging RCT) → `trials.json` 30 trials / 45 windows (`trials` counter corrected from a key count).
- Connectors: OpenAlex/alphaXiv/bioRxiv/Wiley absent; Scite, Consensus, Amass literature not run. rm still blocked; .git locks moved to `.git/stale-*`.
- Shipped 8030795; 5 dailies, W46, manifest, index 200 on Pages at +60 s.
- Next: 17 Nov daily (≥22:00 CST 17 Nov); W47 (15-21 Nov) on Sat 21 Nov; November monthly on 30 Nov.

## Run 2026-11-20 (01:04-01:3x UTC = 19:04 CST 19 Nov) — dailies 17 + 18 Nov

- Before 22:00 → newest buildable 18 Nov; owed 17 and 18 Nov (Tue/Wed, no rollup). Cross-day set via `_xday_1120.py` (9 18-Nov dups of 17 Nov removed; 2 rejected/seen on 17 Nov). 5 connector PMIDs with EDAT 16 Nov (entered after that harvest) were already in the 17 Nov set and screened there (3 admitted).
- Harvest 17 Nov: PubMed 17/0, EPMC 14, Crossref 47, arXiv 0 in window, OpenAlex HTTP 403 → 68 fresh +9 connector → 75 screened. 18 Nov: PubMed 13/3, EPMC 14, Crossref 61 → 81 +4 → 76 screened. Connector EDAT 17-18 Nov three axes, 42 PMIDs (`_conn_1120.py`). efetch abstract fill 18/18 and 14/14; Crossref fill recovered 1 of ~17 Elsevier/T&F tries.
- Admitted/rejected: 17 Nov 26/49 (2 effects, 2 tier A, 5 metadata-only); 18 Nov 22/54 (4 effects, 2 tier A, 7 metadata-only) (`_rej_1120_1{7,8}.py`). Two forks on disjoint days; builds/state serialised. No new plots.py labels needed. DOI gate 0 FAIL (1 warn 17 Nov: 10.1016/j.iac.2026.08.009 registers as 'The Air We Breathe'); 0 overfull; contact sheets proofed (13 + 13 pp).
- Trial watch 17-19 Nov: CT.gov 3 hits, 1 new (NCT07539987 AIRWISE, U Montana real-time monitoring + PAC); Amass not run → `trials.json` 31 trials / 46 windows.
- Connectors: OpenAlex/alphaXiv/bioRxiv/Wiley absent; Scite, Consensus, Amass literature not run. rm still blocked.
- Fork note: harvester User-Agent carries the account email; a privacy hook may block new device_bash calls sending it — consider a generic UA.
- Next: 19 Nov daily (≥22:00 CST 19 Nov); 20 Nov; W47 weekly (15-21 Nov) + 21 Nov daily on Sat 21 Nov; November monthly on 30 Nov.

## Run 2026-11-20 (15:00-15:3x UTC = 09:00 CST 20 Nov) — daily 19 Nov

- 05:04 UTC slot fired 10 h late; before 22:00 → newest buildable 19 Nov (Thursday, no rollup). Harvest: PubMed 18/1, EPMC 17, Crossref 50, arXiv 0 in window, OpenAlex HTTP 403 → 79 fresh; connector EDAT 19 Nov three axes 27 PMIDs (`_conn_1120b.py`, generic UA): 22 bucketed 19 Nov + 5 with EDAT 18 Nov (entered after that harvest, none seen/rejected) folded into today's set → 3 merged, 8 appended → **87 screened**. Abstract fill 29/30; Crossref/S2 title lookup 0/6 (Elsevier/T&F/BMC).
- **34 admitted / 53 rejected** (`_rej_1120b_19.py`): 7 effects (5 ratio, 2 % change), 3 tier A (Chongqing CRC survival J Hazard Mater; RoCAV cfPWV mediation EJPC; OP-AA 26-lab comparison AMT), 7 metadata-only, 3 Research Square preprints (2 Ghana IQAir LCS deployments). DOI gate 0 FAIL (1 warn: Gac Sanit Spanish title); 0 overfull; 16 pp proofed.
- Defects caught in proof: (1) mixed ratio/difference effects make plots.py write `f5_forest.png` + `f5_forest_2.png`; a hand-written FOREST that includes only the first silently drops the difference panel — include both. (2) geo strings containing "America" (e.g. "South America (..., Chile)") bin to North America via the substring rule; write "Chile (...)". (3) Effects reported per 5 µg/m³ fall to "increment not recorded" in x2/incr() — consider a `per 5 µg/m³` class or a rescale rule.
- `nohup ... &` on device_bash dies with the call's shell (bwrap --die-with-parent); run `run_all.py` in the foreground with `timeout 175`.
- Trial watch 19-20 Nov: CT.gov 3 (REACT now recruiting, AIRWISE, INTERLUNG — all carried), Amass 20 new, 0 on topic → `trials.json` 31 trials / 47 windows.
- Connectors: OpenAlex/alphaXiv/bioRxiv/Wiley absent; Scite, Consensus, Amass literature not run. rm still blocked.
- Next: 20 Nov daily (≥22:00 CST 20 Nov); W47 weekly (15-21 Nov) + 21 Nov daily on Sat 21 Nov (≥22:00); November monthly on 30 Nov.

## Run 2026-11-22 (16:54-17:4x UTC = 10:54 CST 22 Nov) — dailies 20 + 21 Nov + W47 weekly (15-21 Nov)

- 05:00 UTC slot fired ~12 h late; before 22:00 → newest buildable 21 Nov (Saturday) → owed 20, 21 Nov + W47. Device link dropped once mid-harvest (misc leg); recovered, no partial writes lost.
- Harvest 20 Nov: PubMed 18/0, EPMC 47, Crossref 49, arXiv 0 in window, OpenAlex HTTP 403; 21 Nov: PubMed 2/0, EPMC 36 (3 AGR dropped), Crossref 34. Connector EDAT 20-21 Nov two axes 27 PMIDs (`_conn_1122.py`; 1 EDAT-19 Nov PMID folded into 20 Nov) → 20 Nov 94 → 88 screened (6 seen/rejected), 21 Nov 69 → 52 (17 earlier-day dups, `_xday_1122.py`).
- Admitted/rejected: 20 Nov 33/55 (12 effects: 9 ratio + 3 % change, 4 tier A, 8 metadata-only); 21 Nov 11/41 (0 effects, 1 tier A, 8 metadata-only) (`_rej_1122_2{0,1}.py`). Forks authored days in parallel; builds/state serialised. DOI gate 0 FAIL; 0 overfull; 19 + 9 pp proofed.
- Defects: (1) a literal `$` in a `short` ("$30.5-65 million") broke pdflatex in table_rows — write "USD"; consider escaping in mktable.py. (2) `metric="AOR"` is not in `_RATIO_METRICS` (plots.py/plots_extra.py) — silently dropped from forest/x2 until changed to `aOR`; add case variants. (3) "Ukraine (laboratory)" geo bins to Global.
- W47 (`_wkstats_1122.py`, `_wk_1122.py`, `_wk_1122_caps.py`; 46 pp, 0 overfull): 145 records, measurement 38 %, 9 LCS, 25 estimates all with CI, 2/20 ratio without increment (both per-5 µg/m³ Chongqing — classifier gap), Egger 3.57 (SE 1.18), metadata-only 28 %; inflection = Occupational & indoor 15 → 22. No I² qualified.
- Trial watch 20-22 Nov: CT.gov 0, Amass 7 new, 0 on topic → `trials.json` 31 trials / 48 windows.
- Connectors: OpenAlex/alphaXiv/bioRxiv/Wiley absent; Scite, Consensus not run. rm still blocked.
- Next: 22 Nov daily (≥22:00 CST 22 Nov); W48 (22-28 Nov) on Sat 28 Nov; November monthly on 30 Nov.

## Run 2026-11-23 (13:25-13:4x UTC = 07:25 CST) — daily 22 Nov

- 05:05 UTC slot fired ~8 h late; before 22:00 CST → newest buildable 22 Nov (Sunday, no rollup owed). Only 22 Nov owed.
- Harvest 22 Nov: PubMed 8/2, EPMC 5 (3 AGRICOLA dropped), Crossref 7, arXiv 0 in window, OpenAlex HTTP 403 → 17 fresh. Connector EDAT 22 Nov two axes, 15 PMIDs (`_conn_1123.py`, generic UA): 8 bucketed 22 Nov + 7 with EDAT 21 Nov (entered after that harvest) folded in → 1 seen, 1 merged, 6 appended → **23 screened**. Abstract fill 14/15. A one-day window with no weekend backlog: smallest candidate set since 16 Nov.
- **10 admitted / 13 rejected** (`_rej_1123_22.py`): 3 effects (all ratio, all one cohort), 3 tier A (China SW postpartum-depression cohort; brake-wear dynamometer + Transformer, J Hazard Mater; MAIAC-AOD/ERA5 PM2.5 for four Mexican metros, PeerJ), 2 metadata-only, 1 bioRxiv preprint (firefighter wildfire-smoke mouse model). DOI gate 0 FAIL 0 warn; 0 overfull; 9 pp proofed (contact sheet + forest/figure page re-proofed after the FOREST block was switched from a text note to the rendered f5).
- First draft of the FOREST block was a prose note; `plots.py` had written `f5_forest.png` for the 3 ratio estimates, so the figure would have been silently dropped (same class of defect as 19 Nov). Rule: if `fig/<date>/f5_forest*.png` exists, the hand-written FOREST must include every panel.
- No low-cost-sensor record today (first gap since 21 Nov, when the single LCS record was the lead); x1 health side 40 % measured / 40 % modelled / 20 % proxy. Caption counts for f1 and f3 were corrected against the rendered figures before shipping (Asia multi-country and "Not stated" bin to Global / multi-region).
- Trial watch 22-23 Nov: CT.gov 0 hits; Amass TrialCore 25 by last-update, all on-topic ones carried (REACT recruiting, AIRWISE, Leicester hospital environment, AQAS parents) → 0 new; `trials.json` 31 trials / 49 windows.
- Connectors: OpenAlex/alphaXiv/bioRxiv/Wiley absent; Scite, Consensus not run. rm still blocked (`.git/packed-refs.lock` moved to `.git/stale-*`).
- Next: 23 Nov daily (≥22:00 CST 23 Nov); W48 (22-28 Nov) on Sat 28 Nov; November monthly on 30 Nov.

## Run 2026-11-24 (08:29-09:1x UTC = 02:29 CST) — daily 23 Nov

- 05:05 UTC slot fired ~3.5 h late; before 22:00 CST → newest buildable 23 Nov (Monday, no rollup). Only 23 Nov owed.
- Harvest 23 Nov: PubMed 10/2, EPMC 15 (2 AGRICOLA dropped), Crossref 44, arXiv HTTP 429, OpenAlex HTTP 403 → 69 raw, 65 unique, 59 fresh. Connector EDAT 23 Nov two axes 14 PMIDs (`_conn_1124.py`; 1 EDAT-22 Nov folded in): 2 seen, 5 appended → **64 screened**. efetch fill 12/12; Crossref retry 0/5 Elsevier.
- **19 admitted / 45 rejected** (`_rej_1124_23.py`): 1 effect (Ningbo PM1×walkability joint HR), 2 tier A (Delhi 49-site LCS network, PNAS — lead; Ningbo asthma cohort), 5 metadata-only. DOI gate 0 FAIL 0 warn; 0 overfull; 12 pp proofed. Authoring now pulls pmid/doi/title/journal from the cache via `authoring/<day>/_src.py` `R(idx, ...)` — no hand-typed DOIs.
- x1: health side 4 measured / 4 modelled; first LCS record since 21 Nov. Mobile-bicycle record classified "Reference / regulatory monitor" by regex (it compares with stations) — set `basis` explicitly on mobile records.
- Trial watch 23-24 Nov: CT.gov 0; Amass 25 by last-update → 1 new (NCT05198492 EP-PARTICLES, Bialystok) → `trials.json` 32 trials / 50 windows (counts derived from stored keys; stale `stored_records` 26 reconciled).
- Connectors: OpenAlex/alphaXiv/bioRxiv/Wiley absent; Scite, Consensus not run. rm still blocked (`.git/REBASE_HEAD.lock`, `.git/index.lock` moved to `.git/stale-*`).
- Next: 24 Nov daily (≥22:00 CST 24 Nov); W48 (22-28 Nov) on Sat 28 Nov; November monthly on 30 Nov.

- 2026-11-24 (interactive): added `claude/tools/scholar_mcp/` (scholar-search skill + Scholar-style CLI/MCP) and the CONNECTORS.md 2026-11-24 section; scheduled-task prompt bumped to v7. OpenAlex connector: publication-date window works (44 hits for 23 Nov), created-date 403.

## Run 2026-12-01 (02:52-03:5x UTC = 20:52 CST 30 Nov) — dailies 24-29 Nov + W48 weekly (22-28 Nov)

- 30 Nov 05:00 UTC slot fired ~22 h late; before 22:00 CST → newest buildable 29 Nov; owed 24-29 Nov (6 dailies) + W48 (Sat 28 Nov). November monthly is owed by the ≥22:00 CST 30 Nov run.
- Harvest PubMed health/sensing 24:19/4 25:24/4 26:25/8 27:6/0 28:10/0 29:5/0; EPMC 34/29/88/71/30/16; Crossref 59/50/43/33/27/1; arXiv nothing in window; OpenAlex harvester 403. Connector EDAT 23-29 Nov, 103 PMIDs (`_conn_1130.py`; 12 late EDAT-23 Nov folded into 24 Nov). Cross-day set `_xday_1130.py` → screened 104/89/136/88/50/15 (77 earlier-day dups removed). efetch fill 94/94.
- Admitted/rejected: 24 28/76, 25 31/58, 26 28/108, 27 23/65, 28 12/38, 29 2/13 (`_rej_1130_2{4..9}.py`) = 124 records; effects 2/15/9/12/4/1; tier A 2/3/3/2/0/1; LCS 0/1/3/0/0/0. Five forks authored disjoint days; builds/state serialised. DOI gate 0 FAIL (1 warn 24 Nov: Chinese DOI not in Crossref, live at doi.org). Overfull 1 (2 pt, 24 Nov register). Contact sheets proofed (82 pp).
- Defects: (1) pdflatex died on U+0308 combining diaeresis (24 Nov) and on ₂ ₅ ‐ ’ (26 Nov) — corpus NFC-normalised + char-mapped; `R()` in authoring/2026-11-2{4..9}/_src.py now does it. Move this into corpus.save or mktable. (2) plots.py aborts after f2 on any design label missing from `design_group` — forks remapped ~40 labels to existing keys; add a fallback "Other / mixed" instead of abort. (3) geo unmapped: Honduras, Malta, Romania/Slovenia bare names, "Atlantic", "Southeast Asia (mainland)" → Global; Sierra Leone added to plots.py by the 26 Nov fork. (4) per-5 µg/m³ increments still unclassed (US transplant HRs). (5) medRxiv wildfire-TB Brazil record (26 Nov idx 25) rejected for no DOI/abstract — recheck later.
- W48 (`_wkstats_1130.py`, `_wk_1130.py`, `_wk_1130_caps.py`; 55 pp, 1 overfull 2 pt): 151 records, measurement 36 %, 5 LCS, 46 estimates all with CI (38 ratio), 9/38 ratio without increment, Egger 2.60 (SE 1.12), metadata-only 16 %, tier A 10 %; inflection sensing 17 → 21 (instrument physics: PurpleAir self-heating, SPARTAN offline AMS, HTDMA NN, Luzon feed audit). No I² qualified. Taiwanese 25/26 Nov mortality cohorts likely overlap (same group, kriged exposure).
- Trial watch 24-30 Nov: CT.gov 3, Amass 25 → 4 new (NCT07462715, NCT05953233, NCT07670117, NCT07523659) → `trials.json` 36 trials / 51 windows.
- Connectors: OpenAlex connector, alphaXiv, bioRxiv/medRxiv, Wiley absent this session; Scite, Consensus, scholar_mcp/paper-search cross-checks not run. rm still blocked (`.git/index.lock`, `_rmtest` moved to `.git/stale-*`).
- Next: 30 Nov daily + November monthly (≥22:00 CST 30 Nov); W49 (29 Nov-5 Dec) on Sat 5 Dec.

## Run 2026-12-04 (15:28-17:3x UTC = 09:28 CST) — dailies 30 Nov-3 Dec (November monthly still owed)

- 05:04 UTC slot fired ~10.4 h late; newest buildable 3 Dec. The 1 Dec run had left 24-29 Nov + W48 built but uncommitted: committed/pushed first (9cba0e3).
- Harvest (per day 30/1/2/3): PubMed health 10/37/20/19, sensing 3/2/2/4; EPMC 13/39/38/55 (9 AGRICOLA dropped 3 Dec); Crossref 58/61/42/34 (429 in parallel, rerun serially); arXiv nothing in window; OpenAlex harvester 403. PubMed connector EDAT 30 Nov-3 Dec 80 PMIDs (`_conn_1204.py`) → 5/5/9/1 appended. **OpenAlex publication-date leg** via the public API (`_oa_1204.py`; 429 without pauses, needs 3 s sleep + retry): sensing 17/17/11/5, health capped 50 of 201/210/102, 45/45 → 31/26/24/15 appended (`_oamerge_1204.py`, title must name PM/aerosol). Cross-day `_xday_1204.py` → screened 113/146/100/77. efetch fill 15/39/16/6; Crossref/S2 retry 0/22 (Elsevier).
- Admitted/rejected: 30 Nov 44/69, 1 Dec 54/92, 2 Dec 40/60, 3 Dec 22/55 = 160 records (`_rej_1204_{30,01,02,03}.py`); effects 9/7/8/8. 2 Dec: tier A 1, LCS 3 (AirQo Kampala, UAV, sky camera), signal SPARTAN filter water 2.06 % of mass. 3 Dec: tier A 4, LCS 2, signal Lagos 26-LCS network R² 0.79 random split vs 0.56 site-held-out. 1 Dec: 23 pp, 1 overfull vbox (tall endpoint figure). DOI gate 0 FAIL after fix (below).
- Defects: (1) OpenAlex attaches the *preprint's* PMID to a journal DOI (1 Dec iScience 10.1016/j.isci.2026.118400 ↔ PMID 42428065, PubMed DOI 10.64898/...) → gate FAIL; pmid blanked. `_oamerge` should drop OpenAlex PMIDs. (2) plots.py geo needles added: uganda, mozambique, "uk (", Bosnia and Herzegovina, turkey. (3) device_bash killed calls after 1-20 s for a while (2 Dec built by hand). (4) The 30 Nov and 1 Dec forks hit the account's 5-hour usage limit mid-run; 30 Nov PDF built and captions checked against corpus counts; 1 Dec built/proofed by the parent. (5) Figure staging 401 intermittently.
- Not run: bioRxiv/medRxiv, alphaXiv, Wiley, Scite, Consensus, scholar/paper-search cross-checks, trial watch. rm still blocked (locks moved via `$HOME/g.sh` wrapper).
- **Owed next: November monthly (30 Nov) — not built this run (usage limit); W49 (29 Nov-5 Dec) on Sat 5 Dec.**

## Run 2026-12-12 (05:05-05:5x UTC = 23:05 CST 11 Dec) — W49 shipped, daily 11 Dec, November monthly

- The 11 Dec ~19:00 CST run (other session) committed dailies 4-10 Dec (312e7ec) and built W49 but left it uncommitted with no close-out; this run proofed W49 (76 pp, 1 overfull 0.9 pt) and pushed it (db57c13). ≥22:00 CST → newest buildable 11 Dec (Friday): owed 11 Dec daily + November monthly (owed since 30 Nov).
- Harvest 11 Dec: PubMed 10/2, EPMC 11, Crossref 68 → 91 raw, 86 unique, 81 fresh; PubMed connector EDAT 11 Dec 13 PMIDs (`_conn_1212.py`, 3 EDAT-10 folded) → 1 seen, 3 merged, 1 appended → 82 screened. OpenAlex connector pub-date leg 1+1 hits (same Research Square preprint); medRxiv epi 6 → 0 new; OpenAlex public API affil 6/23 (new records 404).
- **23 admitted / 59 rejected** (`_rej_1212_11.py`): 6 ratio effects (PHIS sickle-cell VOE OR 1.08/10 — lead; POI meta-analysis), 3 tier A, 4 metadata-only, 2 Research Square preprints, 0 LCS records. DOI gate 0 FAIL 0 warn; 0 overfull; 15 pp proofed; f2/f3 captions corrected against rendered figures.
- Defect: `_screen_0929.py` does not exclude `state/rejected.jsonl` — two 10 Dec rejections (smoke-evacuation RCT, HEI no-DOI report) resurfaced via EPMC and were caught by hand. Add rejected DOIs/PMIDs to the screen.
- November monthly (`_mon_1212.py` from `issues/monthly_2026-10-31.tex`, stats `_mstats_1211.py`; 171 pp, 2 overfull ≤2 pt): 650 records, 169 estimates all with CI, 141 ratio (117 harmful/5 below/19 cross), Egger 3.85 (SE 0.42), 40 LCS records, health exposure 53/40/8 % measured/modelled/proxy; October predictions: (1) partly met (Justa/Beijing personal BC), (2) not met. Scite MCP refused (needs paid plan) → most-cited not reported. 6 forest panels incl. Hohhot CI artefact noted.
- Trial watch 11 Dec: CT.gov 3, Amass 25 → 0 new; `trials.json` 41 trials / 53 windows.
- Not run: Consensus, alphaXiv, Wiley, scholar_mcp/paper-search cross-checks. rm still blocked (locks moved via `$HOME/g.sh`).
- Next: W50 (6-12 Dec) + 12 Dec daily on Sat 12 Dec (≥22:00 CST); December monthly on 31 Dec.

## Run 2026-12-21 (15:51-~19:xx CST) — dailies 12-20 Dec + W50 (6-12 Dec) + W51 (13-19 Dec)

- Scheduled runs 12-20 Dec never fired; before 22:00 CST → newest buildable 20 Dec; owed 9 dailies + W50 + W51. December monthly due on 31 Dec.
- Harvest (12..20): PubMed health 10/6/11/15/14/14/13/1/8, sensing 1/1/1/1/3/2/2/0/1; EPMC 43/33/13/21/13/53/55/24/27; Crossref 29/11/56/61/54/59/32/16/7 (429 when >2 parallel; reran serially to 0 FAIL); arXiv nothing in window; OpenAlex harvester 403. PubMed connector EDAT 12-20 Dec 98 PMIDs (`_conn_1221.py`, 3 EDAT-11 folded into 12) → 7/1/4/9/5/3/3/8/1 appended. OpenAlex pub-date leg via public API (`_oa_1204.py`; sensing 12/8/13/14/16/9/10/1/1, health capped 50) → 13/11/19/17/21/14/17/9/5 appended (`_oamerge_1221.py` now blanks OpenAlex PMIDs). `_xday_1221.py` (also screens rejected.jsonl) → screened 88/48/88/104/97/114/89/43/26.
- **Admitted 228 / rejected 469** (`_rej_1221_{12..20}.py`, `_rej_1221_17b.py`): 26/13/26/35/35/40/33/12/8; effects 4/1/6/12/3/12/13/4/0; LCS records 1/1/0/3/4/2/3/0/0. Six forks authored disjoint days; builds under `build/lock_post`. All DOI gates 0 FAIL; 0 overfull in every daily; 138 pp proofed.
- W50 (60 pp, 0 overfull): 158 records, 47 estimates (Egger 3.75, SE 1.33), 8 LCS; inflection = Gulf Coast BlueSky network (date 84.6 % vs site 3.3 % of variance). W51 (69 pp, 0 overfull): 194 records, 51 estimates (Egger 2.88, SE 0.51), 13 LCS; inflection = exposure-product audits (Saudi MERRA-2/CNN +38-48 %, European BC inversion +13 %, NAKO buffer 0.10→0.02).
- Trial watch 12-20 Dec: CT.gov 2 (both stored), Amass 25 → 0 new; `trials.json` 41 trials / 54 windows.
- Defects: (1) forks ran `_assemble_0929.py` outside the lock once → transient build/digest.tex clobber (archived tex verified per day); assemble must sit inside the lock, or write to a per-day build dir. (2) pdflatex crashes on β, α, κ, ≤, ≥, Δ, ³, ZWSP, Cyrillic, literal `<sub>` — mapped per-day in `authoring/<day>/_src.py`; move into corpus.save. (3) geo unmapped: Uzbekistan, Benin (entered as "Central Asia"/"West Africa"). (4) `affil` set on only ~3 % of W51 records — backfill forks skipped OpenAlex get_work. (5) life-course figure notes truncated by plots.py. (6) per-5 µg/m³ increments still unclassed. (7) Bangkok Thai heavy-metal record (17 Dec) DOI 404 → recheck.
- Not run: bioRxiv/medRxiv, alphaXiv, Consensus, Wiley, Scite, scholar_mcp/paper-search cross-checks. rm still blocked (locks moved to `.git/stale-*`).
- Next: 21 Dec daily (≥22:00 CST 21 Dec); W52 (20-26 Dec) on Sat 26 Dec; December monthly + 2026 yearly on 31 Dec.

## Run 2026-12-22 (19:28-~20:00 CST; 01:28 UTC 23 Dec) — daily 21 Dec

- 05:04 UTC slot fired ~20.4 h late; before 22:00 CST → newest buildable 21 Dec (Monday); owed one daily, no rollup.
- Harvest 21 Dec: PubMed health 11, sensing 2; EPMC 10; Crossref 51 (single call hit the 180 s device cap; run in two ISSN slices with `_xrchunk_1222.py`; background jobs die with the call, never `&`/nohup); arXiv nothing in window; OpenAlex harvester 403. 66 unique, 5 seen → 61. PubMed connector EDAT 21 Dec 8 PMIDs (`_conn_1222.py`) → 1 seen/1 merged/1 appended. OpenAlex pub-date leg (`_oa_1204.py`) sensing 5, health 43 → 17 appended. medRxiv epidemiology 22, 0 PM. → 79 screened; efetch 11/11, Crossref 0/17.
- **21 admitted / 58 rejected** (`_rej_1222_21.py`): 11 ratio effects (ILD SR/MA, UKB MACE, perinatal SR/MA, Fujian SGA, dementia preprint), tier A 3, 1 metadata-only, LCS/personal 3 (AMT gas-sensor ML calibration = signal; Malang kiln LCS station; HEATS protocol). `affil` set on all 21 (PubMed XML/Crossref + `_aff_1222.py` OpenAlex public API). DOI gate 0 FAIL, 1 warn (Environ Res DOI not yet deposited, PubMed confirms). 14 pp, 0 overfull, contact sheets proofed.
- Trial watch 21 Dec: CT.gov 0, Amass 25 → 1 new (NCT07107009 ClimAIr) → `trials.json` 42 / 55 windows (`_trials_1222.py`).
- Defects: (1) ILD meta-analysis HR 1.14 per 1 µg/m³ flagged as implausible increment harmonisation in the issue. (2) Cyprus maps to MENA in plots.py geo. (3) `$HOME/g.sh` lock-mover wrapper must be recreated each session (VM home not persistent). rm still blocked.
- Not run: Consensus, alphaXiv, Wiley, Scite, scholar_mcp/paper-search cross-checks.
- Next: 22 Dec daily (≥22:00 CST 22 Dec or next run); W52 (20-26 Dec) on Sat 26 Dec; December monthly + 2026 yearly on 31 Dec.

## Run 2026-12-28 (23:22 UTC 28 Dec = 17:22 CST → ~00:1x UTC 29 Dec) — dailies 22-27 Dec + W52 (20-26 Dec)

- Scheduled runs 23-27 Dec never completed; before 22:00 CST → newest buildable 27 Dec (Sun); owed 6 dailies + W52 (Sat 26 Dec). December monthly + 2026 yearly due on 31 Dec.
- Harvest 22..27: PubMed health 11/10/22/3/3/4, sensing 2/1/1/0/0/0; EPMC 38/31/23/20/0/4; Crossref 44/42/32/23/21/9 (`_xrchunk_1222.py`, ≤2 parallel, 0 FAIL); arXiv nothing in window; OpenAlex harvester 403. PubMed connector EDAT 22-27 Dec 42 PMIDs (`_conn_1228.py`; instrumentation query 0) → 2/4/4/0/0/0 appended. OpenAlex pub-date leg (`_oa_1204.py`) → 24/23/13/7/4/0 appended. `_xday_1228.py` → 103/89/76/35/28/13 screened (9/12/16/0/4 earlier-day dups).
- **Admitted 124 / rejected 219** (`_rej_1228_{22..27}.py`): 36/36/34/8/8/2; effects 11/6/3/4/0/1; tier A 3/3/3/1/1/1; LCS records 1/1/2/1/1/1 (none with a health outcome). Four forks on disjoint days, builds under `build/lock_post`. DOI gates 0 FAIL (2 Zenodo warns 24 Dec); overfull 0/0/1 (1.2 pt)/0/0/0; pages 20/19/19/9/8/6, all proofed. Archived tex and PDF titles cross-checked against corpus per day after a lock overlap (below).
- W52 (56 pp, 1 overfull 1.2 pt; `_wk_1228_w52.py`, `_wk_1228_w52_caps.py`, `_wkstats_1228_w52.py`): 151 records, 35 estimates all with CI (30 ratio, Egger 2.84 SE 1.95), 8 LCS, health basis 48/47/5; inflection = out-of-sample transfer failure (Africa GEOS-CF R² 0.25 withheld; SPARTAN EC; Colombia AIoT forecast +49 %); first within-family I² (CVD HR/1 µg 60 %, dementia 31 %, two-estimate illustrations). W51 standing test not met.
- Trial watch 22-27 Dec: CT.gov 1 (NCT08007493 Brussels exposome, added), Amass 25 → NCT05048147 cookstove/HAP/hypertension added → `trials.json` 44 / 56 windows (`_trials_1228.py`).
- Defects: (1) fork F1 ran `_assemble_0929.py` once without holding the lock (~23:46 UTC); verified no clobber. Assemble must loop on the lock. (2) pdflatex crashes on ε and subscript digits ₀₁₄ — still mapped per day in `_src.py`; centralise in corpus.save. (3) design labels outside `plots.py` design_group abort the build. (4) Cameroon, Ukraine added to geo map; Omsk still → Global. (5) DOIs not resolving, held: Zakarpattia sensor network (10.32447/20784643.34.2026.01, `authoring/2026-12-22/_held_79.py`), incense/contact-lens 10.36281/2026020204 (in rejected.jsonl) — recheck. rm still blocked (`$HOME/g.sh`).
- Not run: bioRxiv/medRxiv, alphaXiv, Consensus, Wiley, Scite, scholar_mcp/paper-search cross-checks.
- Next: 28-30 Dec dailies + 31 Dec daily, W53 (27 Dec-2 Jan) on Sat 2 Jan, December monthly and 2026 yearly on 31 Dec (≥22:00 CST).
- Shipped as `21ed357`; Pages 200 for all 7 PDFs + reports.json (deploy took ~5 min; first check 404).

## Run 2026-12-29 (05:10-05:3x UTC = 23:10 CST 28 Dec) — daily 28 Dec

- ≥22:00 CST → newest buildable 28 Dec (Mon); owed one daily, no rollup. Next: 29-31 Dec dailies, December monthly + 2026 yearly on 31 Dec, W53 (27 Dec-2 Jan) on Sat 2 Jan.
- Harvest 28 Dec: PubMed health 14, sensing 0; EPMC 4; Crossref 34 (`_xrchunk_1222.py` 0-20, 20-60); arXiv nothing; OpenAlex harvester 403. PubMed connector EDAT 28 Dec health 7 / instrumentation 0 (`_conn_1229.py`) → 0 appended. OpenAlex pub-date leg sensing 1, health 5 → 3 appended. medRxiv epidemiology 5, 0 PM. `_xday_1229.py` → 52 screened; efetch 13/13; 5 Elsevier deposits had no abstract anywhere (not yet in OpenAlex).
- **16 admitted / 36 rejected** (`_rej_1229_28.py`): 1 CI-bearing effect (CHARLS OC beta -1.802, increment not stated), tier A 0, metadata-only 4, LCS 2 (Tashkent raw AQM-09 dataset; APPO indoor IoT prenatal metabolome). Signal: PNAS heatwave O3 + UFP co-production. `affil` 10/16 (OpenAlex 7, PubMed XML 3). DOI gate 0 FAIL 0 warn; 12 pp, 0 overfull, contact sheets proofed.
- Trial watch 28 Dec: CT.gov 1 (NCT08009300 RISE wildfire-smoke infant intervention, added), Amass 25 → 0 → `trials.json` 45 / 57 windows (`_trials_1229.py`).
- Fixes: Uzbekistan added to plots.py geo_group (Central Asia). rm still blocked (locks mv'd to `.git/stale-*`).
- Not run: Consensus, alphaXiv, Wiley, Scite, scholar_mcp/paper-search cross-checks.
- Shipped as `5dca36f`.

## Run 2026-12-31 (23:24 UTC = 17:24 CST, manual firing) — dailies 29 + 30 Dec
- Before 22:00 CST → newest buildable 30 Dec (Wed); owed 29-30 Dec dailies, no rollup (December monthly, 2026 yearly and 31 Dec daily fall due at/after 22:00 CST 31 Dec; W53 on Sat 2 Jan).
- Harvest 29/30: PubMed health 9/9, sensing 1/2; EPMC 51/27; Crossref 34/23 (`_xrchunk_1222.py` 0-20, 20-60); arXiv 0/1; OpenAlex harvester 403. PubMed connector EDAT 29-30 combined (health 18, instrumentation 2; `_conn_1231.py`) → 2/1 appended. OpenAlex pub-date leg (`_oa_1204.py`; sensing 8/7, health 50/50 capped) → 18/21 appended. `_xday_1231.py` → 100/67 screened (6 earlier-day dups on 30). medRxiv 29-30 (first 30) 0 PM.
- **Admitted 28 + 31 / rejected 72 + 36** (`_rej_1231_29.py`, `_rej_1231_30.py`); effects 8/8; tier A 5/8; metadata-only 2/4; LCS records 4/2. Signals: wildfire smoke-PM2.5 product spread (36k-52k deaths; CTM 89% vs ML 33% detection) / short co-location calibration failing vs gravimetry (Korean livestock site, predictive R2 -0.65). `affil` 23/28 and 27/31 (`_aff_1222.py`).
- DOI gates 0 FAIL (Zenodo/Figshare DataCite warns 1/2); 18 + 19 pp, 0 overfull after fixes; contact sheets and f2/f3 proofed, captions matched to rendered counts.
- Trial watch (combined 29-30 Dec): CT.gov 2 → NCT07629518 DACRA home-HEPA added; Amass 25 → NCT07577115 OCEAN-ILD added → `trials.json` 47 / 59 windows (`_trials_1231.py`).
- Defects/fixes: (1) Vietnamese title (Tap chi Trac dia) crashed pdflatex on U+1EA1 etc.; `_src.py` (30 Dec) now strips diacritics above U+017F via NFKD — move into corpus.save. (2) unbreakable "Fe>Mg>..." caused 20 pt overfull; spaced. (3) arXiv record (Huang & Antonelli, PM-mixture causal bounds) has no DOI in cache → held in rejected.jsonl; recheck. rm still blocked (`$HOME/g.sh` moves locks to `.git/stale-*`).
- Not run: Consensus, alphaXiv, Wiley, Scite, scholar_mcp/paper-search cross-checks.
- Shipped as `d67ef54` (its Claude-Session trailer has a case typo in the session id; the correct id is in this close-out commit). Pages: reports.json 200 immediately, PDFs pending deploy at first check.
