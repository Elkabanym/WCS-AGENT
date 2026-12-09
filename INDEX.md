# INDEX – where to find everything

> **PrIME WCS KB.** New here (agent or person)? Read [START-HERE.md](START-HERE.md) first. Map of everything: [INDEX.md](INDEX.md).
## 1. Route by question
| Question | Go to |
|---|---|
| Messages are not reaching the WCS | [INTAKE.md](INTAKE.md) §2 → [knowledge/WCS-FLOW.md](knowledge/WCS-FLOW.md) layers 1–4 → [troubleshooting/WCS-PLAYBOOK.md](troubleshooting/WCS-PLAYBOOK.md) |
| The WCS answers but PrIME does nothing | [knowledge/WCS-FLOW.md](knowledge/WCS-FLOW.md) layers 5–7 → playbook |
| How does PrIME / MOCA work | [knowledge/PRIME-BASICS.md](knowledge/PRIME-BASICS.md) |
| What did the SE teach about X | [knowledge/TAUGHT.md](knowledge/TAUGHT.md) (search the term) |
| A specific WCS system | [interfaces/](interfaces/) (one file per system, from [interfaces/_TEMPLATE.md](interfaces/_TEMPLATE.md)) |
| Which query to run | [sql/README.md](sql/README.md) |
| What a word means | [GLOSSARY.md](GLOSSARY.md) |
| What is still unknown | [OPEN-QUESTIONS.md](OPEN-QUESTIONS.md) |
| Add a new teaching | [knowledge/INGEST-A-LESSON.md](knowledge/INGEST-A-LESSON.md) |

## 2. IDs
| Scheme | Meaning | Where |
|---|---|---|
| `T-###` | A fact the SE taught (law) | knowledge/TAUGHT.md |
| `W##` | Symptom → cause → check → fix | troubleshooting/WCS-PLAYBOOK.md |
| `OQ-##` | Open question or conflict | OPEN-QUESTIONS.md |
| `L##` | Lesson learned from a real incident | LESSONS-LEARNED.md |
| `Q-##` | Intake question | INTAKE.md |

## 3. Labels
TAUGHT (law) · CONFIRMED-DATA · CONFIRMED-CODE · CONFIRMED-DOC · ASSUMPTION · [VERIFY]. Rules: [AGENTS.md](AGENTS.md) §2.

## 4. Grep recipes
```bash
grep -rn "T-012" knowledge/           # a taught fact
grep -rni "heartbeat" --include=*.md .  # a topic everywhere
grep -rn "\[VERIFY\]" --include=*.md . | wc -l   # how much is still unknown
```

## 5. File map
Every file must match a row (the checker enforces it).

| Path | Purpose |
|---|---|
| `START-HERE.md` | Orientation and reading order |
| `AGENTS.md` | Rules for every agent |
| `CLAUDE.md` | Claude entry point |
| `.github/copilot-instructions.md` | GitHub Copilot entry point |
| `PROJECT-INSTRUCTIONS.md` | Text to paste into an agent's settings |
| `INDEX.md` | This map |
| `INTAKE.md` | What to ask before diagnosing |
| `GLOSSARY.md` | Terms |
| `OPEN-QUESTIONS.md` | Unknowns and conflicts |
| `LESSONS-LEARNED.md` | Real incidents |
| `CHANGELOG.md` | What changed |
| `README.md` | Repo front page for people |
| `knowledge/*.md` | Taught facts, PrIME basics, the WCS flow, how to ingest a lesson |
| `knowledge/videos/*.md` | One file per SE video: outline and transcript notes |
| `interfaces/*.md` | One file per WCS system |
| `troubleshooting/*.md` | Playbooks |
| `sql/README.md` | Query catalog |
| `sql/*.sql` | Read-only diagnostic queries |
| `code/README.md` | Rules for saved source code |
| `exports/README.md` | Rules for saved PrIME output |
| `tools/kb_check.py` | Checker: `python3 tools/kb_check.py` |
