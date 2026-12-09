/* find_tables.sql
   Purpose : Find tables by a name fragment, for example the integrator tables (try SL_ or the WCS name).
   Params  : <FRAGMENT> in upper case
   Output  : owner, table_name
   Read    : Use the names found here instead of guessing; then record them in TAUGHT or close OQ-01.
   Label   : CONFIRMED-DATA (Oracle data dictionary)
*/
select owner, table_name
  from all_tables
 where table_name like '%<FRAGMENT>%'
 order by owner, table_name
