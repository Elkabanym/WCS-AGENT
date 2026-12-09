/* job_status.sql
   Purpose : Scheduled jobs (for example interface or polling jobs) and whether they are on.
   Params  : <JOB_FRAGMENT> in upper case
   Output  : job_id, enabled, type, timer, start_delay, grp_nam
   Read    : enabled 0 = the job never runs.
   Label   : CONFIRMED-DATA (TACO project schema)
*/
select job_id, enabled, type, timer, start_delay, grp_nam
  from job_definition
 where upper(job_id) like '%<JOB_FRAGMENT>%'
 order by job_id
