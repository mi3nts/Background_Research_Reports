# -*- coding: utf-8 -*-
exec(open("authoring/2026-12-05/_src.py", encoding="utf-8").read())
P = [
 R(44, tier='C', basis='Model (CTM / LUR / ML)', sub=corpus.SENS, affil="",
  short='Metadata only (Atmospheric Research, Crossref deposit, no abstract): adaptive residual approach to short-range PM10 forecasting during the Northeast Monsoon in northwestern Taiwan',
  design='Metadata only (no abstract)',
  pm='Not recoverable from metadata; title indicates station PM10 forecasting', geo='Taiwan (northwest)',
  endpoint='Not recoverable from metadata (short-range PM10 forecast skill)',
  n="Metadata only. The single-author Crossref deposit carries no abstract, so no forecast skill is asserted. The title indicates an adaptive residual-correction approach to short-range PM10 forecasting for the Northeast Monsoon in northwestern Taiwan. Weakness: no abstract means horizon, baseline model, station count and error metrics are all unknown, so the record cannot be weighed against other forecasting work. Relevance: residual correction of a physical or statistical forecast is the same mechanism used to calibrate low-cost sensor networks against reference monitors."),
 R(63, tier='C', basis='Review / no primary exposure', sub=corpus.SENS, affil="",
  short='Metadata only (Zenodo deposit, no abstract): literature review of Transformer-based architectures for multivariate air quality index prediction',
  design='Metadata only (no abstract)',
  pm='Not recoverable from metadata; AQI prediction implies multivariate pollutant inputs including PM',
  geo='Global / multi-region', endpoint='Not recoverable from metadata (review of model architectures)',
  n="Metadata only. The Zenodo record carries no abstract, so no conclusion is asserted. The title indicates a review of Transformer-based architectures applied to multivariate air quality index prediction. Weakness: a self-deposited review with no abstract, no indexed venue and no visible peer review; the number of studies covered and the comparison basis are unknown, and reviews of this kind frequently report benchmark numbers that are not comparable across datasets. Relevance: sequence models are now the default for LCS-network forecasting, so the state of that literature matters, but this record supplies no evidence about it."),
 R(56, tier='B', basis='Model (CTM / LUR / ML)', sub=corpus.BURD, affil="Huazhong Agricultural University, China; Queensland University of Technology, Australia",
  short='Spatial RD at the Qinling-Huaihe heating boundary, China: a 1% rise in PM2.5 cuts night-light output 0.25%; service employment -4.99%, manufacturing -2.44%, secondary output per capita -5.38%, firm entry -4.21 to -5.18%',
  design='Ecological / registry analysis', pm='PM2.5 exposure contrast induced by the Qinling-Huaihe winter heating boundary (spatial regression discontinuity)',
  geo='China', endpoint='Sectoral employment, output per capita, firm entry and night-time light intensity',
  n="A spatial regression discontinuity exploiting China's Qinling-Huaihe heating policy boundary estimated effects of pollution exposure on local economic activity. Employment fell 4.99% in services and 2.44% in manufacturing; output per capita fell 5.38% (secondary) and 4.21% (tertiary); firm entry fell 4.21% (secondary) and 5.18% (tertiary). Aggregated, a 1% increase in PM2.5 reduced night-light-measured output by 0.25%. A mirror test around the 2013 air-quality reform reportedly reverses the effects. Weakness: no confidence intervals are reported in the abstract, the heating boundary shifts many things besides PM2.5 (heating fuel cost, climate, historical institutions), and night lights are a coarse output proxy; the estimates are elasticities at the boundary, not transferable to other settings. Relevance: economic co-benefit arguments for dense monitoring rest on this literature, which is why the identification deserves scrutiny."),
]
