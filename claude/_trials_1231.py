# Trial watch windows 2026-12-29 and 2026-12-30 (2026-12-31 run; one combined query covering both days); counts derived from stored keys.
import json
t = json.load(open("state/trials.json"))
WW = ["2026-12-29 -> 2026-12-29", "2026-12-30 -> 2026-12-30"]
NEW = {
 "NCT07629518": {"title": "Democratizing Access to Cleaner Residential Air (DACRA)", "status": "RECRUITING", "study_type": "INTERVENTIONAL", "phase": "NA", "sponsor": "Douglas Brugge (NHLBI collaborator)", "enrollment": 66, "interventions": ["Portable air purifiers with HEPA filtration", "Portable air purifiers without filtration (sham)"], "conditions": ["Cardiovascular (CV) Risk"], "start_date": "2026-11", "primary_completion": "2028-05", "first_seen_window": "2026-12-29 -> 2026-12-30", "source": "ClinicalTrials.gov MCP search_trials; Amass TrialCore"},
 "NCT07577115": {"title": "OCEAN-ILD: Occupational and Environmental Exposures Analysis in Interstitial Lung Diseases", "status": "ACTIVE_NOT_RECRUITING", "study_type": "OBSERVATIONAL", "phase": "", "sponsor": "Istituto Clinico Humanitas", "enrollment": 1000, "interventions": ["standard interview"], "conditions": ["ILD", "Exposure to Household Air Pollution", "ILD Progression and Exposure to Outdoor Pollutants"], "start_date": "2026-04", "primary_completion": "2034-12", "first_seen_window": "2026-12-29 -> 2026-12-30", "source": "Amass TrialCore"},
}
NOTE = ["CT.gov LastUpdatePostDate 29-30 Dec: 2 (NCT07629518 DACRA HEPA sham-controlled, n=66, added; NCT04610294 ORACLE operating-room air sterilisation, surgical-site infection, off topic). Amass 25 by write date >=29 Dec: NCT07577115 OCEAN-ILD exposure questionnaire cohort added; NCT05230784 PURI-HF already stored; rest off topic.",
        "Covered by the combined 29-30 Dec query (see 29 Dec window); no additional trials."]
for W, note, hits, kept in zip(WW, NOTE, [27, 0], [2, 0]):
    if any(w.get("window") == W for w in t["windows"]): continue
    if kept:
        for k, v in NEW.items():
            if k not in t: t[k] = v
    t["windows"].append({"window": W, "queried": "2026-12-31T23Z", "source": "ClinicalTrials.gov MCP search_trials (LastUpdatePostDate 2026-12-29..30); Amass TrialCore (minLastUpdateDate 2026-12-29)", "filter": "particulate matter|air pollution|PM2.5|air purifier|air filtration|wildfire smoke|cookstove", "hits": hits, "kept": kept, "note": note})
ks = [k for k, v in t.items() if isinstance(v, dict)]
t["trials"] = len(ks); t["stored_records"] = len(ks); t["windows_count"] = len(t["windows"])
json.dump(t, open("state/trials.json", "w"), indent=1, ensure_ascii=False)
print("trials", t["trials"], "windows", t["windows_count"])
