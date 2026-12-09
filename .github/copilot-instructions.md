# GitHub Copilot – repository instructions

> **PrIME WCS KB.** New here (agent or person)? Read [START-HERE.md](../START-HERE.md) first. Map of everything: [INDEX.md](../INDEX.md).
This repository is the **PrIME WCS connection knowledge base**. There is nothing to build or run.

1. Read `START-HERE.md`, then `AGENTS.md` (rules), then use `INDEX.md` to find files.
2. `knowledge/TAUGHT.md` is law: it beats code, data and your general knowledge. Raise conflicts in `OPEN-QUESTIONS.md`.
3. For a specific problem, first ask for the data in `INTAKE.md`.
4. Debug by layer (`knowledge/WCS-FLOW.md`), then the playbook (`troubleshooting/WCS-PLAYBOOK.md`).
5. TEST before PROD. No SQL DML on configuration tables. No host names, ports or passwords.
6. After an edit run `python3 tools/kb_check.py` (must pass) and add a `CHANGELOG.md` row.
