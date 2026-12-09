# GLOSSARY

> **PrIME WCS KB.** New here (agent or person)? Read [START-HERE.md](START-HERE.md) first. Map of everything: [INDEX.md](INDEX.md).
| Term | Meaning | Label |
|---|---|---|
| PrIME | The company's Blue Yonder (formerly JDA / RedPrairie) WMS installation | CONFIRMED-DOC |
| MOCA | The PrIME command language and server. Commands are verb-noun clauses, SQL in `[ ]`, Groovy in `[[ ]]` | CONFIRMED-CODE |
| WCS | Warehouse control system: the automation layer (conveyors, sorters, AS/RS, ATLS) that PrIME sends work to and gets results from | CONFIRMED-DOC |
| Integrator | The Blue Yonder component that turns PrIME events into outbound messages and inbound messages into PrIME transactions. Table and command names: [VERIFY] | ASSUMPTION |
| Event | A named business event raised in MOCA (`sl_log event where evt_id = '...'`). The integrator turns it into an outbound message | CONFIRMED-CODE (TACO) |
| sys_id | The external system an event or message belongs to (example: `DCS`) | CONFIRMED-CODE (TACO) |
| Lex Edit | Desktop tool to run MOCA and SQL against a PrIME instance | CONFIRMED-DOC |
| Status 510 | Lex Edit's "No data found" (MOCA -1403). Normal for a select with no rows | CONFIRMED-DATA |
| Policy | Configuration row in `poldat` (read through `poldat_view`), keyed by polcod / polvar / polval / warehouse | CONFIRMED-DATA |
| `----` | The template warehouse: its policy rows apply to every warehouse without its own row | CONFIRMED-CODE |
| Replica | A delayed copy of PrIME data (for reporting). Never use it to diagnose a live problem | CONFIRMED-DOC |
| <add terms from the SE's video> | | TAUGHT |
