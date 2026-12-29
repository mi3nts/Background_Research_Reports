# Trial watch window 2026-12-28 (2026-12-29 run): append window, add new trials; counts derived from stored keys.
import json
t = json.load(open("state/trials.json"))
W = "2026-12-28 -> 2026-12-28"
NEW = {
 "NCT08009300": {"title": "Reducing Infant Smoke Exposure (RISE): Evaluation of a Wildfire Smoke Intervention in Early Life", "status": "NOT_YET_RECRUITING", "study_type": "INTERVENTIONAL", "phase": "NA", "sponsor": "University of Washington", "enrollment": 250, "interventions": ["The RISE Program"], "conditions": ["Infant ALL", "Respiratory", "Respiratory Allergic Diseases", "Respiratory Infection", "Wildfire", "Air Pollution"], "start_date": "2026-12", "primary_completion": "2030-10", "first_seen_window": W, "source": "ClinicalTrials.gov MCP search_trials"},
}
if not any(w.get("window") == W for w in t["windows"]):
    for k, v in NEW.items():
        if k not in t: t[k] = v
    t["windows"].append({"window": W, "queried": "2026-12-29T05Z", "source": "ClinicalTrials.gov MCP search_trials (LastUpdatePostDate 2026-12-28); Amass TrialCore (minLastUpdateDate 2026-12-28)", "filter": "condition air pollution|particulate matter|PM2.5|wildfire smoke", "hits": 26, "kept": 1, "note": "CT.gov 1: NCT08009300 RISE wildfire-smoke infant intervention (UW/NIEHS, n=250, not yet recruiting) added. Amass 25 by Amass write date: all off topic."})
ks = [k for k, v in t.items() if isinstance(v, dict)]
t["trials"] = len(ks); t["stored_records"] = len(ks); t["windows_count"] = len(t["windows"])
json.dump(t, open("state/trials.json", "w"), indent=1, ensure_ascii=False)
print("trials", t["trials"], "windows", t["windows_count"])
