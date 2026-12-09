# INTAKE – what to ask before diagnosing

> **PrIME WCS KB.** New here (agent or person)? Read [START-HERE.md](START-HERE.md) first. Map of everything: [INDEX.md](INDEX.md).
## 1. Who is asking
- **Site user** (no PrIME access): ask what they saw (Q-01–Q-05), in plain words.
- **Support / IT** (can run queries): also ask for the query output (Q-06 onward).
- Unsure: ask the plain facts, then add one line: "If you can run queries in PrIME, please also send …".

## 2. The questions
| ID | Ask | Why |
|---|---|---|
| Q-01 | Which WCS system and which warehouse (WH_ID)? | Each WCS has its own interface file and settings |
| Q-02 | What should have happened, and what happened instead? | Defines the failing message type |
| Q-03 | One example: the order, load, LPN, trailer or task ID | Lets us trace one message end to end |
| Q-04 | When did it start? Has anything changed (deploy, network, WCS restart)? | Separates a break from a design gap |
| Q-05 | Is it all messages, one message type, or one example? | All = connection layer; one type = mapping or setup; one example = data |
| Q-06 | Output of the event / outbound query for the example ([sql/README.md](sql/README.md)) [VERIFY query] | Did PrIME create the message? |
| Q-07 | Output of the communication status query [VERIFY query] | Is the connection up? |
| Q-08 | The integrator or job log lines around the time | Errors and retries |
| Q-09 | What the WCS side shows for the same ID (screenshot or log) | Did the WCS receive and answer? |

## 3. How to ask (template)
> To find the cause I need a few things:
> 1. <Q-03 wording> – so I can follow one message.
> 2. <Q-06 query, with the ID filled in> – shows whether PrIME created it.
> 3. <Q-07 query> – shows whether the connection is up.
> Run them in PrIME (not a replica) and paste the result or a screenshot.

## 4. If the data cannot be had
Give the likely causes, labeled ASSUMPTION, each with the query that would confirm it.
