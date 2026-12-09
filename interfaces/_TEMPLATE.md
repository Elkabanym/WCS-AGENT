# Interface: <WCS NAME> (<sys_id>)

> **PrIME WCS KB.** New here (agent or person)? Read [START-HERE.md](../START-HERE.md) first. Map of everything: [INDEX.md](../INDEX.md).
Copy this file to `interfaces/<sys_id>.md` for each WCS. Fill from TAUGHT and data; mark unknowns [VERIFY].

| Field | Value | Label |
|---|---|---|
| WCS system and vendor | <name> | |
| `sys_id` in PrIME | <id> | |
| Warehouses (WH_ID) | <list> | |
| Transport | <socket / MQ / HTTP / file> (no host names or ports here) | |
| Owner on the WCS side | <team / role> | |

## Messages
| Direction | Event / message | Triggered by | PrIME table or command it touches | Notes | TAUGHT |
|---|---|---|---|---|---|
| PrIME → WCS | <evt_id> | <transaction> | | | |
| WCS → PrIME | <message> | <WCS action> | | | |

## Settings that control it
| Where | Name | Meaning | Label |
|---|---|---|---|
| Policy | <polcod / polvar / polval> | | |

## Known problems
See [../troubleshooting/WCS-PLAYBOOK.md](../troubleshooting/WCS-PLAYBOOK.md) rows for this `sys_id`.
