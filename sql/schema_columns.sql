/* schema_columns.sql
   Purpose : Columns of a table in this database (find out what really exists before writing a query).
   Params  : <TABLE> in upper case
   Output  : owner, column_name, data_type, data_length, nullable
   Read    : A column the code uses but not listed here = ORA-00904 when that code runs.
   Label   : CONFIRMED-DATA (Oracle data dictionary)
*/
select owner, column_name, data_type, data_length, nullable
  from all_tab_columns
 where table_name = '<TABLE>'
 order by owner, column_id
