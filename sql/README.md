# SQL – read-only diagnostic queries

> **PrIME WCS KB.** New here (agent or person)? Read [START-HERE.md](../START-HERE.md) first. Map of everything: [INDEX.md](../INDEX.md).
- Read-only only (`select`). Run in PrIME, never a replica. In Lex Edit wrap SQL in `[ ]`.
- Every file starts with a header: Purpose, Params, Output, Read (how to read the result), Label.
- Replace every `<...>` before running; a leftover placeholder gives "510 – No data found".

| File | Purpose | Label |
|---|---|---|
| [schema_columns.sql](schema_columns.sql) | Which columns a table has in this database | CONFIRMED-DATA |
| [find_tables.sql](find_tables.sql) | Find tables by name fragment (for example integrator tables) | CONFIRMED-DATA |
| [job_status.sql](job_status.sql) | Scheduled jobs and whether they are on | CONFIRMED-DATA |
| [command_source.sql](command_source.sql) | A command's source and custom level | CONFIRMED-DATA |
| [recent_policy_changes.sql](recent_policy_changes.sql) | Policies changed recently ("it worked yesterday") | CONFIRMED-DATA |
