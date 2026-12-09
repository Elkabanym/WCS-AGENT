/* command_source.sql
   Purpose : The source and custom level of a MOCA command (what the system really runs).
   Params  : <COMMAND_FRAGMENT> in lower case
   Output  : les_cmd_id, cust_lvl, syntax
   Read    : The highest cust_lvl version is the one that runs. Save the source in code/ to cite it.
   Label   : CONFIRMED-DATA (TACO project schema)
*/
select les_cmd_id, cust_lvl, syntax
  from les_cmd
 where les_cmd_id like '%<COMMAND_FRAGMENT>%'
 order by les_cmd_id, cust_lvl
