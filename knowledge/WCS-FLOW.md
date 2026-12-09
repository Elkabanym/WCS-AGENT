# WCS FLOW – the layers of a PrIME ↔ WCS message

> **PrIME WCS KB.** New here (agent or person)? Read [START-HERE.md](../START-HERE.md) first. Map of everything: [INDEX.md](../INDEX.md).
Debug from the top. The **first layer that is wrong** is the cause; the rest are symptoms. Each layer: what should happen, how to check it, what breaks. Rows marked [VERIFY] are filled from TAUGHT.

| Layer | What should happen | How to check | Typical failures | TAUGHT |
|---|---|---|---|---|
| 1. Business trigger | A PrIME transaction (allocation, pick, receipt, move, job) reaches the point that should notify the WCS | The transaction's own tables (for example `wrkque`, `pckwrk_*`, `trlr`) and `dlytrn` | Transaction never happened; wrong status; setup missing (policy, area, item) | |
| 2. Event raised | MOCA raises the event (`sl_log event where evt_id = ...`) for the right `sys_id` | Event table [VERIFY], job or trigger log | Event not configured for this warehouse; command not called; policy points to the wrong system | |
| 3. Outbound message built | The integrator turns the event into an outbound message (mapping, filters) | Outbound header/detail tables [VERIFY] with status | Mapping error; filter drops it; missing field; status stuck in error | |
| 4. Transport | The communication layer sends it to the WCS (socket, MQ, HTTP, file) [VERIFY per interface] | Communication status [VERIFY]; integrator log | Connection down; WCS host not listening; credentials or certificate; queue full | |
| 5. WCS receives and answers | The WCS accepts (ack) and later sends results | WCS log / screen (from the WCS team) | Rejected format; unknown ID; WCS-side error | |
| 6. Inbound message | The answer arrives in PrIME and is queued | Inbound tables [VERIFY] with status | Not received; parse error; wrong `sys_id` | |
| 7. PrIME processing | The inbound message runs its MOCA (updates work, inventory, custom tables such as `var_...`) | The target tables and `dlytrn` | Command error; data not in the expected state; duplicates | |

## Fast split
| What you see | Look first at |
|---|---|
| **Nothing** reaches the WCS for **any** message | Layer 4 (transport) |
| Only one message **type** fails | Layers 2–3 (event and mapping) for that type |
| Only one **example** fails | Layer 1 (its data) and layer 3 (its message status) |
| WCS has it, PrIME did nothing | Layers 6–7 |
| It worked yesterday | What changed: deploys (code `les_cmd`), policies (recent `moddte`), network |

## Real example (CONFIRMED-CODE, TACO MOVEIN "FPDS")
1. Layer 1: a receiving or storage trailer is a move-in candidate and the policy `GET-DEST-FROM-WCS` is on.
2. Layer 2: no answer in `var_atls_fpds` for that trailer in the last N minutes → `sl_log event where evt_id = 'VAR_ATLS_FPDS_REQUEST' and sys_id = 'DCS' ...`, destination from policy `VAR-TRAILER / ATLS / DESTINATION-SYSTEM`; the job logs `Action is WAIT`.
3. Layers 3–6: the integrator sends it; the WCS answers; a row lands in `var_atls_fpds`.
4. Layer 7: next run, the job finds the row (`Action is CONTINUE`) and picks a door whose `locmst.vc_fpds_loc` matches the answer.
5. Symptom "`to be evaluated in next run` forever" = the answer never came back: debug layers 3–6.
