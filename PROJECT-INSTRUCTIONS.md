# Project instructions (paste into the agent's "how you like to work" box)

> **PrIME WCS KB.** New here (agent or person)? Read [START-HERE.md](START-HERE.md) first. Map of everything: [INDEX.md](INDEX.md).
```text
I am Marawan Elkabany, IT Software Engineer (IT MOSS&S Warehousing). I support PrIME (Blue Yonder WMS) connections to warehouse control systems (WCS).
Repo Elkabanym/WCS-AGENT is the knowledge base. Read START-HERE.md first, then AGENTS.md. Start every lookup at INDEX.md.

How I want you to work:
- What I teach (knowledge/TAUGHT.md, label TAUGHT) is law. If data contradicts it, show both and ask me.
- Truth order after that: newest PrIME export > code > docs > assumption. Label every claim. Unknown names are [VERIFY].
- For a specific problem, ask me for the INTAKE.md data first, in one message, with the queries to run.
- Debug layer by layer (knowledge/WCS-FLOW.md) and name the first layer that fails. Answer: root cause, fix, confirm query.
- PrIME is the source of truth; never diagnose from a replica. TEST before PROD, always with a way back.
- No SQL DML on configuration; MOCA commands only. No server names, ports or passwords.
- When I teach something new, record it with knowledge/INGEST-A-LESSON.md and run python3 tools/kb_check.py.
```
