# LESSONS LEARNED – real incidents

> **PrIME WCS KB.** New here (agent or person)? Read [START-HERE.md](START-HERE.md) first. Map of everything: [INDEX.md](INDEX.md).
| ID | Symptom | Root cause | Fix | Where / when | Label |
|---|---|---|---|---|---|
| L01 | Diagnosis from a replica disagreed with PrIME | The replica lagged 1–2 hours | Query PrIME directly | TACO project | CONFIRMED-DATA |
| L02 | A query returned "510 – No data found" and was read as "empty" | The filter still had placeholder values such as `<ID1>` | Replace every `<...>` before running; 510 means no row matched the filter | TACO project | CONFIRMED-DATA |
