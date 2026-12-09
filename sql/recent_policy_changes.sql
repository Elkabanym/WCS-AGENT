/* recent_policy_changes.sql
   Purpose : Policies changed in the last N days ("it worked yesterday").
   Params  : <POLCOD> (for example the interface's policy code), <DAYS>
   Output  : moddte, mod_usr_id, wh_id_tmpl, polvar, polval, srtseq, rtstr1, rtstr2, rtnum1
   Read    : Deleted rows do not show; compare with the last saved export.
   Label   : CONFIRMED-DATA (TACO project schema)
*/
select moddte, mod_usr_id, wh_id_tmpl, polvar, polval, srtseq, rtstr1, rtstr2, rtnum1
  from poldat
 where polcod = '<POLCOD>'
   and moddte >= sysdate - <DAYS>
 order by moddte desc
