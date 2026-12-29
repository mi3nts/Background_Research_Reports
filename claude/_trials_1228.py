# Trial watch window 2026-12-22 -> 2026-12-27 (2026-12-28 run): append window, add new trials; counts derived from stored keys.
import json
t = json.load(open("state/trials.json"))
W = "2026-12-22 -> 2026-12-27"
NEW = {
 "NCT08007493": {"title": "Effect of Individual and External Urban Exposomes on Markers of Cardiovascular Risk", "status": "RECRUITING", "study_type": "OBSERVATIONAL", "phase": None, "sponsor": "Universitair Ziekenhuis Brussel", "enrollment": 1250, "interventions": [], "conditions": ["Cardiovascular (CV) Risk", "Cardiovascular Disease", "Exposome", "Environmental Exposures"], "start_date": "2026-12", "primary_completion": "2028-06", "first_seen_window": W, "source": "ClinicalTrials.gov MCP search_trials"},
 "NCT05048147": {"title": "Community Mobilization for Improved Clean Cookstove Uptake, Household Air Pollution Reduction, and Hypertension Control", "status": "ACTIVE_NOT_RECRUITING", "study_type": "INTERVENTIONAL", "phase": "NA", "sponsor": "NYU Langone Health", "enrollment": 1280, "interventions": ["Community Mobilization"], "conditions": ["Hypertension"], "start_date": "2023-04-11", "primary_completion": "2025-03-26", "first_seen_window": W, "source": "Amass TrialCore"},
}
if not any(w.get("window") == W for w in t["windows"]):
    for k, v in NEW.items():
        if k not in t: t[k] = v
    t["windows"].append({"window": W, "queried": "2026-12-29T00Z", "source": "ClinicalTrials.gov MCP search_trials (LastUpdatePostDate 2026-12-22..27); Amass TrialCore (minLastUpdateDate 2026-12-22)", "filter": "condition air pollution|particulate matter|PM2.5|wildfire smoke", "hits": 26, "kept": 2, "note": "CT.gov 1: NCT08007493 Brussels urban-exposome CV-risk cohort (n=1250, recruiting, individual + external exposome) added. Amass 25 by Amass write date: NCT05048147 clean-cookstove community mobilisation/HAP/hypertension hybrid trial (NYU, n=1280, active not recruiting) added; NCT07298967 ORCHARDS-AIR (household viral air surveillance, not PM), NCT07018466 burn-pit tele-exercise (exposure is eligibility only) outside the watch; rest off topic."})
ks = [k for k, v in t.items() if isinstance(v, dict)]
t["trials"] = len(ks); t["stored_records"] = len(ks); t["windows_count"] = len(t["windows"])
json.dump(t, open("state/trials.json", "w"), indent=1, ensure_ascii=False)
print("trials", t["trials"], "windows", t["windows_count"])
