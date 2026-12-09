# WCS PLAYBOOK – symptom → cause → check → fix

> **PrIME WCS KB.** New here (agent or person)? Read [START-HERE.md](../START-HERE.md) first. Map of everything: [INDEX.md](../INDEX.md).
One row per symptom. Cite TAUGHT IDs. Layers: [../knowledge/WCS-FLOW.md](../knowledge/WCS-FLOW.md).

| ID | Symptom | Layer | Likely cause | Check (query or screen) | Fix | Label / source |
|---|---|---|---|---|---|---|
| W01 | No message of any kind reaches the WCS | 4 | Connection down | Communication status [VERIFY] | <from TAUGHT> | ASSUMPTION |
| W02 | One message type never reaches the WCS | 2–3 | Event not raised or mapping fails for that type | Event and outbound status for one example [VERIFY] | <from TAUGHT> | ASSUMPTION |
| W03 | Job keeps logging WAIT / "to be evaluated in next run" | 3–6 | The WCS answer never arrives in PrIME | The custom answer table (for FPDS: `var_atls_fpds`) for that ID | Fix the layer that drops it | CONFIRMED-CODE (TACO) |
| W04 | ORA-00904 invalid column in a job or interface command | 7 | Code expects a column this schema does not have | `all_tab_columns` for the table | Add the column (deploy) or turn the feature off | CONFIRMED-DATA (TACO) |
| W05 | Query returns "510 – No data found" | – | No row matched the filter (often placeholders left in) | Re-read the `where` clause | Fill real values | CONFIRMED-DATA |
