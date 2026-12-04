# -*- coding: utf-8 -*-
W = "2026-11-28 -> 2026-11-28"
E = [
 dict(label="Angina onset,\nPM2.5 lag 3", exposure="Per IQR (10.4 ug/m3) satellite-derived PM2.5 at lag 3; +6.44% odds expressed as OR, Fujian case-crossover (16,476 cases)", est=1.0644, lo=1.0322, hi=1.0976, metric="OR", src="Fujian angina case-crossover", inc="per IQR / SD"),
 dict(label="Angina onset,\nPM2.5-10 lag 0-3", exposure="Per IQR (6.9 ug/m3) satellite-derived coarse PM at lag 0-3; +5.53% odds expressed as OR, Fujian case-crossover", est=1.0553, lo=1.0241, hi=1.0875, metric="OR", src="Fujian angina case-crossover", inc="per IQR / SD"),
 dict(label="Grandchild preterm birth,\ngrandmother PM10", exposure="Grandmother's pregnancy census-tract PM10 (increment not stated), three-generation South Carolina records", est=1.11, lo=1.04, hi=1.19, metric="aOR", src="South Carolina three-generation cohort"),
 dict(label="Grandchild preterm birth,\nBlack grandmother PM10", exposure="As above, Black families (n=38,596); White families aOR 1.01 (0.91-1.12)", est=1.20, lo=1.10, hi=1.31, metric="aOR", src="South Carolina three-generation cohort"),
]
L = [
 dict(n=1, note="Three-generation\npreterm birth,\nSouth Carolina"),
 dict(n=0, note=""),
 dict(n=0, note=""),
 dict(n=2, note="Fujian angina;\ncommuter dose"),
 dict(n=0, note=""),
]
