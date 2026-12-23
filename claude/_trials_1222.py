# Trial watch window 2026-12-21 (2026-12-22 run): append window, add new trials; counts derived from stored keys.
import json
t = json.load(open("state/trials.json"))
W = "2026-12-21 -> 2026-12-21"
if not any(w.get("window") == W for w in t["windows"]):
    if "NCT07107009" not in t:
        t["NCT07107009"] = {"title": "ClimAIr: AI to Assess the Impact of Pollution and Climate on Respiratory Health in Europe", "status": "NOT_YET_RECRUITING", "study_type": "OBSERVATIONAL", "phase": None, "sponsor": "Fundacion Publica Andaluza para la Investigacion de Malaga en Biomedicina y Salud", "enrollment": 1906, "interventions": [], "conditions": ["Allergic Rhinitis", "Asthma"], "start_date": "2026-01-31", "primary_completion": "2026-06-30", "first_seen_window": W, "source": "Amass TrialCore"}
    t["windows"].append({"window": W, "queried": "2026-12-23T02Z", "source": "ClinicalTrials.gov MCP search_trials (LastUpdatePostDate 2026-12-21); Amass TrialCore (minLastUpdateDate 2026-12-21)", "filter": "condition air pollution|particulate matter|PM2.5|wildfire smoke", "hits": 25, "kept": 1, "note": "CT.gov 0. Amass 25 by Amass write date: NCT07107009 ClimAIr (21-partner European federated-learning observational study, air pollution/climate and asthma/allergic rhinitis, n~1906, not yet recruiting) added; NCT07283250 parent air-quality awareness scale (completed Jan 2026) and NCT04020237 (lapsed COPD PM education) outside the watch; rest off topic."})
ks = [k for k, v in t.items() if isinstance(v, dict)]
t["trials"] = len(ks); t["stored_records"] = len(ks); t["windows_count"] = len(t["windows"])
json.dump(t, open("state/trials.json", "w"), indent=1, ensure_ascii=False)
print("trials", t["trials"], "windows", t["windows_count"])
