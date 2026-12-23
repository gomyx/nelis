-- 0042_cleanup.sql
DROP TABLE IF EXISTS tmp_import;
DROP TABLE audit_old;
drop index idx_users_email; DROP VIEW v_active;
-- DROP TABLE never_run;
DROP SEQUENCE IF EXISTS order_seq;
