-- Permissions for a least-privilege role for the hourly job (docs/ops/open_user_actions.md, item 2).
--
-- THIS FILE IS EXECUTED BY A TEST. tests/integration/test_db_idempotency.py creates a throwaway
-- role, applies exactly this file to it in a scratch schema, and then runs the backend's real
-- write paths AS that role -- saving predictions, grading outcomes, writing and grading shadow
-- rows, recording errors, publishing the snapshot -- and checks that everything the role must
-- NOT be able to do is refused. The SQL shown to a human and the SQL that was proven are the
-- same text, because an earlier hand-written version of this was wrong twice (see below).
--
-- Deliberately NOT in this file: CREATE ROLE. Creating a login role with a password is an
-- account-creation step and belongs to the project owner, who runs (on their own computer):
--
--     python -m agent.database.setup_role
--
-- It generates the password, creates the role and applies this file in one transaction, checks the
-- result, tests the login, and puts the new connection string on the clipboard for the GitHub secret.
-- Do NOT type `CREATE ROLE ... PASSWORD 'plain text'` into the SQL editor instead: Postgres keeps the
-- text of executed statements (pg_stat_statements, and possibly the statement log), so the password
-- would be stored in plain text. setup_role sends only the SCRAM verifier, computed locally. Keep the `postgres`
-- connection string for `python -m agent.migrate`: schema changes need the tables' owner, and
-- since 2026-09-23 the hourly job never makes schema changes.
--
-- Why policies at all: since schema version 4 every table has Row Level Security on with no
-- policies. `postgres` bypasses RLS; this role must not, so it gets policies of its own, each
-- scoped TO this role alone -- none of them is reachable through Supabase's public API, and the
-- live security check (python -m agent.database.security) would report any that were.
--
-- Two mistakes this file exists to prevent, both made in the hand-written version on 2026-09-23:
--   1. grants alone, no policies: under RLS the role would have seen no rows and inserted nothing;
--   2. an UPDATE policy with USING but no WITH CHECK: Postgres then applies the USING condition to
--      the UPDATED row too, so "outcome_status IS NULL" would have rejected every grading, since
--      grading is precisely what sets outcome_status.

GRANT USAGE ON SCHEMA public TO bitcoin_agent;

-- the record: read and append, never change (the append-only triggers refuse that anyway)
GRANT SELECT, INSERT ON predictions, prediction_outcomes TO bitcoin_agent;
CREATE POLICY backend_read   ON predictions         FOR SELECT TO bitcoin_agent USING (true);
CREATE POLICY backend_insert ON predictions         FOR INSERT TO bitcoin_agent WITH CHECK (true);
CREATE POLICY backend_read   ON prediction_outcomes FOR SELECT TO bitcoin_agent USING (true);
CREATE POLICY backend_insert ON prediction_outcomes FOR INSERT TO bitcoin_agent WITH CHECK (true);

-- the schema version: read only
GRANT SELECT ON schema_meta TO bitcoin_agent;
CREATE POLICY backend_read ON schema_meta FOR SELECT TO bitcoin_agent USING (true);

-- the shadow record: append, and write each row's outcome exactly once
GRANT SELECT, INSERT ON shadow_move_size, shadow_run_errors TO bitcoin_agent;
GRANT UPDATE (outcome_status, outcome_close, outcome_return, outcome_large, outcome_checked_at)
  ON shadow_move_size TO bitcoin_agent;
CREATE POLICY backend_read   ON shadow_move_size  FOR SELECT TO bitcoin_agent USING (true);
CREATE POLICY backend_insert ON shadow_move_size  FOR INSERT TO bitcoin_agent WITH CHECK (true);
-- USING: only rows not yet graded may be touched. WITH CHECK (true): the graded result is allowed,
-- because without it the USING condition would be applied to the new row and refuse every grading.
CREATE POLICY backend_grade  ON shadow_move_size  FOR UPDATE TO bitcoin_agent
  USING (outcome_status IS NULL) WITH CHECK (true);
CREATE POLICY backend_read   ON shadow_run_errors FOR SELECT TO bitcoin_agent USING (true);
CREATE POLICY backend_insert ON shadow_run_errors FOR INSERT TO bitcoin_agent WITH CHECK (true);

-- the published snapshot: one row, replaced every hour
GRANT SELECT, INSERT, UPDATE ON backend_state TO bitcoin_agent;
CREATE POLICY backend_read    ON backend_state FOR SELECT TO bitcoin_agent USING (true);
CREATE POLICY backend_insert  ON backend_state FOR INSERT TO bitcoin_agent WITH CHECK (true);
CREATE POLICY backend_replace ON backend_state FOR UPDATE TO bitcoin_agent USING (true) WITH CHECK (true);

-- the private stats read model (2026-09-27, docs/api/stats_access.md): two derived caches the reporting
-- workflow replaces after each hourly run (agent/reporting/publish.py). Nothing in the system reads them back.
GRANT SELECT, INSERT, UPDATE ON reporting_snapshot, reporting_runs TO bitcoin_agent;
CREATE POLICY backend_read    ON reporting_snapshot FOR SELECT TO bitcoin_agent USING (true);
CREATE POLICY backend_insert  ON reporting_snapshot FOR INSERT TO bitcoin_agent WITH CHECK (true);
CREATE POLICY backend_replace ON reporting_snapshot FOR UPDATE TO bitcoin_agent USING (true) WITH CHECK (true);
CREATE POLICY backend_read    ON reporting_runs     FOR SELECT TO bitcoin_agent USING (true);
CREATE POLICY backend_insert  ON reporting_runs     FOR INSERT TO bitcoin_agent WITH CHECK (true);
CREATE POLICY backend_replace ON reporting_runs     FOR UPDATE TO bitcoin_agent USING (true) WITH CHECK (true);
-- (2026-10-05) the incident history: append only -- read and insert, never change (a trigger refuses that anyway)
GRANT SELECT, INSERT ON reporting_incidents TO bitcoin_agent;
CREATE POLICY backend_read    ON reporting_incidents FOR SELECT TO bitcoin_agent USING (true);
CREATE POLICY backend_insert  ON reporting_incidents FOR INSERT TO bitcoin_agent WITH CHECK (true);

-- (2026-10-15) the prospective direction shadow track (E034, research/DIRECTION_TRACK.md): append, and write each
-- row's outcome exactly once; its own error log, append only. The same shape as the move-size shadow's rights.
GRANT SELECT, INSERT ON shadow_direction, shadow_direction_errors TO bitcoin_agent;
GRANT UPDATE (outcome_status, outcome_close, outcome_return, outcome_up, outcome_checked_at)
  ON shadow_direction TO bitcoin_agent;
CREATE POLICY backend_read   ON shadow_direction        FOR SELECT TO bitcoin_agent USING (true);
CREATE POLICY backend_insert ON shadow_direction        FOR INSERT TO bitcoin_agent WITH CHECK (true);
CREATE POLICY backend_grade  ON shadow_direction        FOR UPDATE TO bitcoin_agent
  USING (outcome_status IS NULL) WITH CHECK (true);
CREATE POLICY backend_read   ON shadow_direction_errors FOR SELECT TO bitcoin_agent USING (true);
CREATE POLICY backend_insert ON shadow_direction_errors FOR INSERT TO bitcoin_agent WITH CHECK (true);
-- (2026-10-16) the direction track's own health record (agent.direction_shadow.health): append only
GRANT SELECT, INSERT ON shadow_direction_health TO bitcoin_agent;
CREATE POLICY backend_read   ON shadow_direction_health FOR SELECT TO bitcoin_agent USING (true);
CREATE POLICY backend_insert ON shadow_direction_health FOR INSERT TO bitcoin_agent WITH CHECK (true);

-- (2026-11-16) papirhandelen (E042, research/experiments/E042_paper_trading.json): bare tillegg, aldri endring
GRANT SELECT, INSERT ON paper_days, paper_ledger, paper_errors TO bitcoin_agent;
CREATE POLICY backend_read   ON paper_days   FOR SELECT TO bitcoin_agent USING (true);
CREATE POLICY backend_insert ON paper_days   FOR INSERT TO bitcoin_agent WITH CHECK (true);
CREATE POLICY backend_read   ON paper_ledger FOR SELECT TO bitcoin_agent USING (true);
CREATE POLICY backend_insert ON paper_ledger FOR INSERT TO bitcoin_agent WITH CHECK (true);
CREATE POLICY backend_read   ON paper_errors FOR SELECT TO bitcoin_agent USING (true);
CREATE POLICY backend_insert ON paper_errors FOR INSERT TO bitcoin_agent WITH CHECK (true);
-- (2026-11-16, E042 tillegg 1) Firis marked og handler hver time: bare tillegg
GRANT SELECT, INSERT ON firi_quotes, firi_trades TO bitcoin_agent;
CREATE POLICY backend_read   ON firi_quotes FOR SELECT TO bitcoin_agent USING (true);
CREATE POLICY backend_insert ON firi_quotes FOR INSERT TO bitcoin_agent WITH CHECK (true);
CREATE POLICY backend_read   ON firi_trades FOR SELECT TO bitcoin_agent USING (true);
CREATE POLICY backend_insert ON firi_trades FOR INSERT TO bitcoin_agent WITH CHECK (true);
-- (2026-11-16) papirsidens dokument: én rad som byttes ut hver time (som reporting_snapshot)
GRANT SELECT, INSERT, UPDATE ON paper_snapshot TO bitcoin_agent;
CREATE POLICY backend_read    ON paper_snapshot FOR SELECT TO bitcoin_agent USING (true);
CREATE POLICY backend_insert  ON paper_snapshot FOR INSERT TO bitcoin_agent WITH CHECK (true);
CREATE POLICY backend_replace ON paper_snapshot FOR UPDATE TO bitcoin_agent USING (true) WITH CHECK (true);

-- (2026-12-02, E044) kontoene som følger signalet hver time: bare tillegg
GRANT SELECT, INSERT ON paper_signal_ledger TO bitcoin_agent;
CREATE POLICY backend_read   ON paper_signal_ledger FOR SELECT TO bitcoin_agent USING (true);
CREATE POLICY backend_insert ON paper_signal_ledger FOR INSERT TO bitcoin_agent WITH CHECK (true);

-- (2026-11-16) markedskontekst for retningsforskningen (retningsplanen, kandidat B): bare tillegg
GRANT SELECT, INSERT ON context_hourly, context_errors TO bitcoin_agent;
CREATE POLICY backend_read   ON context_hourly FOR SELECT TO bitcoin_agent USING (true);
CREATE POLICY backend_insert ON context_hourly FOR INSERT TO bitcoin_agent WITH CHECK (true);
CREATE POLICY backend_read   ON context_errors FOR SELECT TO bitcoin_agent USING (true);
CREATE POLICY backend_insert ON context_errors FOR INSERT TO bitcoin_agent WITH CHECK (true);

-- the BIGSERIAL ids
GRANT USAGE, SELECT ON ALL SEQUENCES IN SCHEMA public TO bitcoin_agent;
