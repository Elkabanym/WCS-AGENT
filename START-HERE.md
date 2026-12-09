# START HERE – PrIME WCS connection knowledge base

> **PrIME WCS KB.** New here (agent or person)? Read [START-HERE.md](START-HERE.md) first. Map of everything: [INDEX.md](INDEX.md).
You are working with the knowledge base for **PrIME ↔ WCS connections**: how PrIME (Blue Yonder WMS, MOCA) exchanges messages with a warehouse control system, and how to debug a connection that is not working.

## 1. Read in this order
1. This file.
2. [AGENTS.md](AGENTS.md): the rules every agent follows (truth order, labels, safety).
3. [INDEX.md](INDEX.md): where everything is. Start every lookup there.
4. [INTAKE.md](INTAKE.md): what to ask a person before you diagnose anything.
5. [knowledge/PRIME-BASICS.md](knowledge/PRIME-BASICS.md): how PrIME and MOCA work.
6. [knowledge/WCS-FLOW.md](knowledge/WCS-FLOW.md): the layers of a WCS message, end to end.
7. [troubleshooting/WCS-PLAYBOOK.md](troubleshooting/WCS-PLAYBOOK.md): symptom → cause → check → fix.

## 2. The one rule that beats every other
**What the SE teaches is law.** Facts in [knowledge/TAUGHT.md](knowledge/TAUGHT.md) (from the SE's videos, transcripts and direct statements, label TAUGHT) win over every other source, including your own general knowledge of Blue Yonder.
If live PrIME data seems to contradict a TAUGHT fact, do not overrule it: show both, add an OPEN-QUESTIONS row of type C (conflict) and ask the SE.

## 3. How to help someone
1. Find out what they are seeing: [INTAKE.md](INTAKE.md). Ask for the missing facts in **one** message, with the exact queries to run.
2. Walk the layers in [knowledge/WCS-FLOW.md](knowledge/WCS-FLOW.md) from the WMS side out. Find the **first layer that is wrong**; everything after it is a symptom.
3. Answer: root cause, then the fix, then the query that confirms it. Label every claim.
4. Never change anything in PROD from a guess. TEST first, with a way back.

## 4. Status
| Item | State |
|---|---|
| PrIME / MOCA basics | Written from a TACO project (CONFIRMED in that environment). Check against TAUGHT |
| WCS message flow | Skeleton only. Filled from the SE's video ([knowledge/TAUGHT.md](knowledge/TAUGHT.md)) |
| Integrator table and command names | [VERIFY] until TAUGHT or confirmed by a query |
| WCS systems | Template: [interfaces/_TEMPLATE.md](interfaces/_TEMPLATE.md) |
