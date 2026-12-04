# -*- coding: utf-8 -*-
exec(open("authoring/2026-12-01/_src.py", encoding="utf-8").read())
P = [
 R(126, tier='C', basis='Low-cost sensor / network', sub=corpus.SENS, affil="",
  short='Arduino/ESP8266 IoT prototype with gas and particulate sensors and a random-forest AQI estimator (reported test R2 0.9995); data, code and calibration logs no longer available',
  design='Instrument development', pm='Low-cost gas and particulate sensors on an IoT node; project-specific AQI',
  geo='Not stated', endpoint='AQI estimation error (MSE, MAE, R2)',
  n="A low-cost IoT prototype (Arduino Uno, NodeMCU ESP8266) logs gas, particulate, temperature and humidity readings to a MySQL database with a web interface; a random forest estimates a project-specific AQI. On 7,525 observations (6,020 train, 1,505 test) the deployed model reported MSE 0.89, MAE 0.047 and R2 0.9995. The authors state plainly that the raw data, code, split, target formula and calibration logs are no longer available, so the values cannot be reproduced and do not show forecasting skill. Weakness: no reference calibration; an AQI computed from the same sensor inputs makes near-perfect R2 trivial. Relevance: an unusually candid example of why LCS-plus-ML claims need reference co-location and archived data before they mean anything."),
 R(133, tier='C', basis='Reference / regulatory monitor', sub=corpus.SENS, affil="",
  short='Multi-kernel decomposition-aware fusion LSTM for station PM2.5 forecasting on the Beijing datasets: lowest RMSE at 3 h (37.42 ug/m3, R2 0.841) among six recurrent baselines',
  design='Deep-learning model', pm='Hourly station PM2.5 (Beijing single-site and multi-site public datasets)',
  geo='China (Beijing)', endpoint='Forecast RMSE, MAPE, R2 at 1, 3 and 5 h',
  n="A compact LSTM with a correction branch that splits trend and residual using moving-average kernels of 3, 5 and 7 steps, fused through a learned selector (MK-DAF-LSTM), was tested on the Beijing PM2.5 single-site dataset at 1, 3 and 5 h horizons and on four stations of the Beijing multi-site dataset. At 3 h it had the lowest RMSE (37.42 ug/m3) and highest R2 (0.841) against LSTM, GRU, BiLSTM, CNN-LSTM, DAF-LSTM and attention-LSTM; across three seeds RMSE was 37.59 +/- 0.20. Weakness: no persistence or linear baseline and no significance test - exactly the failure the 1 Dec Zenodo review names; spatial dependence is ignored. Relevance: forecasting methods for sensor networks should be benchmarked against persistence before they are adopted."),
 R(136, tier='C', basis='Reference / regulatory monitor', sub=corpus.SENS, affil="",
  short='Agra 2020: daily PM2.5 fell 45.6% in lockdown (88.8 to 48.3 ug/m3) and rebounded; ANN with meteorology plus gases predicts PM2.5 at RMSE 16.46, R 0.96 for the year',
  design='Deep-learning model', pm='Daily monitoring-station PM2.5, gases and meteorology, Agra 2020',
  geo='India (Agra)', endpoint='PM2.5 change by lockdown phase; ANN/RF prediction skill',
  n="Station PM2.5 in Agra across the 2020 pre-lockdown, lockdown and post-lockdown phases: mean daily concentration fell from 88.80 +/- 53.78 to 48.28 +/- 23.62 ug/m3 (-45.6%, Kruskal-Wallis p 1.1e-6) and returned to 87.8 ug/m3 afterwards. ANNs using meteorology and gaseous pollutants predicted PM2.5 with MAE 11.47, RMSE 16.46, R 0.96 for the whole year; a model with only solar radiation, CO and wind did poorly (RMSE 84.89). Random forest beat linear regression for same-day AQI. Weakness: the lockdown contrast is unadjusted for meteorology, and gaseous co-pollutants measured at the same station make the PM2.5 'prediction' largely nowcasting. Relevance: co-pollutant-driven gap filling is how sparse LCS records are often completed - this shows the skill collapses without them."),
 R(62, tier='C', basis='Reference / regulatory monitor', sub=corpus.SENS, affil="",
  short='Metadata only: deep-learning framework for air-quality anomaly detection, causal discovery and non-linear forecasting, Craiova, Romania (Atmospheric Environment)',
  design='Metadata only (no abstract)', pm='Not stated (urban air-quality monitoring data)',
  geo='Romania (Craiova)', endpoint='Not stated',
  n="Metadata only: no abstract was available from Crossref, PubMed or Europe PMC at screening. The title describes a deep-learning framework combining anomaly detection, causal discovery and non-linear forecasting for air quality in Craiova, Romania, published in Atmospheric Environment. No finding is asserted here. Relevance: anomaly detection is a core QA step for sensor networks; flagged for follow-up to see whether low-cost sensor data are among the inputs."),
]
