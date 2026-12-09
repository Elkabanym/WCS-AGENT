# INGEST A LESSON – turning a video or a statement into knowledge

> **PrIME WCS KB.** New here (agent or person)? Read [START-HERE.md](../START-HERE.md) first. Map of everything: [INDEX.md](../INDEX.md).
Use this every time the SE teaches something (video, call, chat).

## From a video
1. Save notes as `knowledge/videos/<NN>-<short-title>.md` from [videos/_TEMPLATE.md](videos/_TEMPLATE.md): outline with timestamps, then the transcript or notes.
2. For every **fact** (a rule, a name, a step, a cause), add one row to [TAUGHT.md](TAUGHT.md):
   - next free `T-###` ID, never reuse one;
   - the SE's meaning in one line; keep exact names (tables, commands, events, screens) exactly as said or shown;
   - `Source` = video file and timestamp.
3. For every **procedure**, write numbered steps in the matching doc ([WCS-FLOW.md](WCS-FLOW.md) layer, the interface file, or the playbook) and cite the `T-###` IDs.
4. For every **symptom → cause** the SE describes, add a `W##` row to [../troubleshooting/WCS-PLAYBOOK.md](../troubleshooting/WCS-PLAYBOOK.md).
5. For every name the SE uses, replace the matching `[VERIFY]` elsewhere in the repo and close the OPEN-QUESTIONS row with "Resolved <date>: T-###".
6. If a teaching contradicts something already in the repo, the teaching wins: fix the other file and note the change in CHANGELOG.md. If it contradicts **live data**, add a type C row to OPEN-QUESTIONS.md and ask the SE.
7. Run `python3 tools/kb_check.py` and add a CHANGELOG.md row.

## From a direct statement
Same as above, with `Source` = "SE, YYYY-MM-DD".

## Quality bar
- One fact per row. No "maybe" in TAUGHT: uncertain items go to OPEN-QUESTIONS.md.
- Names exact; no invented examples presented as real.
- Write for someone with no context: what, where, why.
