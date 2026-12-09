# PrIME BASICS – how PrIME and MOCA work

> **PrIME WCS KB.** New here (agent or person)? Read [START-HERE.md](../START-HERE.md) first. Map of everything: [INDEX.md](../INDEX.md).
Learned on a PrIME project (TACO Lite, yard automation jobs) by running and reading real MOCA in TEST. Labels refer to that environment; any TAUGHT row overrides this file.

## 1. The pieces
| Piece | What it is | Label |
|---|---|---|
| Oracle database | All PrIME data. SQL is Oracle SQL (`nvl`, `decode`, `sysdate`, `dual`, `listagg`) | CONFIRMED-CODE |
| MOCA server | Runs MOCA commands; the only way PrIME logic runs | CONFIRMED-CODE |
| MOCA commands | Verb-noun commands (`create policy`, `write daily transaction`, `generate next number`, `sl_log event`) plus local custom ones | CONFIRMED-CODE |
| `les_cmd` | Table of command source; `cust_lvl` marks custom levels (local custom code at a higher level) | CONFIRMED-DATA |
| `job_definition` | Scheduled jobs: `job_id`, `enabled`, `type` (timer), `timer`, `start_delay`, `grp_nam`, the command, the log file | CONFIRMED-DATA |
| Logs | Job logs under `$LESDIR/log/<JOB>.log`. Trace lines come from `moca.trace(...)` or custom trace helpers | CONFIRMED-CODE |
| Lex Edit | Client to run MOCA/SQL. Shows a status line and the last result set | CONFIRMED-DATA |
| Replica (RTDS/HVR, DART) | Delayed copy for reporting. Lags 1–2 h. **Never diagnose from it** | CONFIRMED-DOC |

## 2. MOCA syntax (what you need to read and write it)
| Item | Meaning | Label |
|---|---|---|
| `[select ...]` | SQL in square brackets. Each row becomes a set of `@variables` for what follows | CONFIRMED-CODE |
| `[[ ... ]]` | Groovy. `moca.executeCommand(cmd)` runs MOCA and returns a result set; `moca.trace(...)` writes to the log | CONFIRMED-CODE |
| `a \| b` | Pipe: run b once for **each row** of a, with a's columns as `@vars`. If a has no rows (error caught), b runs once with `@?` set | CONFIRMED-CODE |
| `a & b` | Union of result sets; binds tighter than `\|` | CONFIRMED-DOC (MOCA grammar) |
| `a ; b` | Run in sequence | CONFIRMED-DOC |
| `catch(-1403, 510)` | Swallow the listed error codes; `@?` holds the status | CONFIRMED-CODE |
| `if (@? = 0) { ... }` | Branch on the last status | CONFIRMED-CODE |
| `publish data where x = '1'` | Make a one-row result set (a way to pass values on) | CONFIRMED-CODE |
| `@var`, `@@var` | Variable from the stack; `@@` = environment variable (for example `@@LOCALE_ID`) | CONFIRMED-CODE |
| `/* */` | Comments. Avoid `--`, and avoid `[` `]` inside strings or comments (breaks bracket parsing) | CONFIRMED-DATA |
| Colons in SQL | Can be read as bind variables; avoid them in literals (use `to_date(x, 'YYYYMMDDHH24MISS')`) | CONFIRMED-DATA |

## 3. Status codes
| Code | Meaning | Label |
|---|---|---|
| 0 | OK | CONFIRMED-CODE |
| -1403 | No rows (Oracle "no data found") inside MOCA | CONFIRMED-CODE |
| 510 | How Lex Edit shows "No data found". As the last step of a paste: just "nothing to show". Elsewhere it stops the command unless caught | CONFIRMED-DATA |
| ORA-xxxxx | Oracle error passed through (for example ORA-00904 invalid column: the column does not exist in this schema) | CONFIRMED-DATA |

One Lex Edit paste is one MOCA request: if it succeeds it commits; if a step fails, the whole paste is undone (CONFIRMED-DATA in TEST; re-check per database).

## 4. Configuration: policies
| Fact | Label |
|---|---|
| Base table `poldat`; read through `poldat_view`. Key: `polcod, polvar, polval, wh_id_tmpl, srtseq`. Values: `rtstr1, rtstr2, rtnum1, rtnum2, rtflt1, rtflt2` | CONFIRMED-DATA |
| The view copies every `----` (template) row to each warehouse that has **no own row** for that polval. One own row hides **all** `----` rows for that polval | CONFIRMED-CODE (view text) |
| Code often reads policies with `get cached policy where polcod = ... and polvar = ... and polval = ... and wh_id = ...` (cached: a change may need a cache refresh) [VERIFY cache refresh] | CONFIRMED-CODE |
| Template text such as `[Yard_Status]` in a policy is read literally and never matches real data | CONFIRMED-CODE |

## 5. Integrator: how PrIME talks to other systems
| Fact | Label |
|---|---|
| A MOCA command raises an outbound event with `sl_log event where evt_id = '<EVENT>' and sys_id = '<SYSTEM>' and <field> = @value ...`. Real example: `evt_id = 'VAR_ATLS_FPDS_REQUEST'`, `sys_id = 'DCS'`, fields `DST_WH_ID`, `TRLR_ID`, `CARCOD`, `WCS_ID`, `MANUAL_REQUEST` | CONFIRMED-CODE |
| The destination system and WCS id for that event came from a policy (`VAR-TRAILER / ATLS / DESTINATION-SYSTEM`, rtstr1 / rtstr2) | CONFIRMED-CODE |
| The answer came back into a custom table (`var_atls_fpds`, with `ins_dt`), which the job polled: "no answer within N minutes → ask again and WAIT" | CONFIRMED-CODE |
| Custom tables and commands start with `var_` / `usr_` / `uc_` | CONFIRMED-DATA |
| The integrator's own tables (event data, outbound message headers and details, communication definitions and status) and screens: names [VERIFY] (OQ-01). Commonly cited Blue Yonder names include `sl_evt_data`, `sl_ifd_data_hdr`, `sl_ifd_data_dtl`, `sl_eo_data_hdr`; confirm in your version before using them | ASSUMPTION |

## 6. Changing configuration safely (MOCA, not SQL DML)
- Add rows: `publish data where ... & publish data where ... | create policy`.
- Remove rows, one at a time, guarded:
```
[select polcod, polvar, polval, wh_id_tmpl wh_id, srtseq from poldat where <filter>] catch(-1403, 510)
|
if (@? = 0)
{
    remove policy where polcod = @polcod and polvar = @polvar and polval = @polval
      and wh_id = @wh_id and wh_id_tmpl = @wh_id and srtseq = @srtseq
}
```
- Without the `if (@? = 0)` guard, the right side runs once even when the select found nothing.
- End every paste with a check select that shows OK / CHECK.
- PROD-only steps (log levels) in a separate file, never in the TEST run file.

## 7. Tables worth knowing (yard and inventory)
`trlr` (trailers), `car_move` (carrier moves), `trlract` (trailer activity), `wrkque` (directed work), `deferred_exec` (deferred commands), `dlytrn` (daily transactions: audit trail), `locmst` / `aremst` (locations / areas), `aisle_dckloc` (staging lane → door), `invlod` / `invsub` / `invdtl` (inventory), `prtmst_view` (items), `rcvtrk` / `rcvinv` / `rcvlin` (receiving), `ord`, `shipment`, `pckwrk_*` (picks), `dscmst` (code → description: colnam, colval, lngdsc). CONFIRMED-DATA in that environment; columns differ by version: check with `all_tab_columns`.

## 8. Habits that save time
- Find real codes before writing values (`dscmst`): sites describe things in words ("Empty"), WMS stores codes (`MT`).
- Column missing (ORA-00904)? Check `all_tab_columns` for that schema; TEST and PROD can differ.
- Code is the same in TEST and PROD only if someone confirmed it; compare `les_cmd` source lengths or hashes.
- After a code deploy, a security refresh may be needed [VERIFY per site].
