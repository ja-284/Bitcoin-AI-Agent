# Bitcoin AI Analysis Agent

## Project Goal

An AI-assisted system that checks on Bitcoin on a regular schedule and produces one of three signals — **BUY, HOLD, or SELL** — along with a **confidence level** and a **plain-language explanation**.

It looks at price/history, trends, volume, momentum (technical indicators), chart patterns, and relevant news. Each of these gets its own score, and the scores combine into one overall score plus a confidence level.

The system leans on solid, deterministic math (indicators, formulas) for anything math can reliably do, and uses AI specifically where AI adds real value (mainly reading/interpreting news, and writing explanations) — not as a vague "will Bitcoin go up?" question.

**This is analysis only.** It does not place real trades — not in this phase, and not any time soon.

## Current stage (read first): POST-500H MONITORING-ONLY MODE (since 2026-10-13)

The registered 500-hour first look was taken on 2026-10-13 (`research/monitoring/checkpoint_500h.md`; no
verdict, by registration). The strict readiness audit after it is revision 3 of
`docs/research/readiness_gate.md`, with addendum 2 (2026-10-15): **20 PASS, 2 PARTIAL, a RELEASE CANDIDATE, not
FINAL.** The PARTIALs: row 8, calibration (prospective evidence does not yet confirm it; no miscalibration is
established either), and row 21, prospective monitoring (the calendar).
**Operational truth lives in `docs/ops/STATUS.md` + `status.json`** (one dated snapshot; every figure
names the command that is its source; `tests/test_status_docs.py` keeps the two and the code's versions
in agreement). The checkpoint rules live in `research/LIVE_EVALUATION.md`.

- The live system, data collection, heartbeat and watchdog keep running unattended; hourly health is
  checked at each session; real production, security, data-integrity and reliability problems are still
  fixed; scheduled audits still run.
- **No predictive tuning, no frontend, no ML, no new research experiment** unless new live or system
  evidence raises a genuinely new question. The frozen model `move_size_1h_v1` continues untouched. The
  2,000-hour checkpoint (the E012 verdict, ≈ 2026-12-14) and the 5,000-hour checkpoint (the E013 verdict)
  stay exactly as registered.
- **Approved operational changes** (the user's decision, 2026-10-11), one at a time, each with tests and its
  own commit:
  1. the single-missed-hour alarm — **done 2026-10-14** (`afdb5ca`);
  2. keeping GitHub's trigger responses — **done 2026-10-14** (`76c7aff`, `68dd8d3`);
  3. a separate review of news cost and value, with no change to the live weights or model — **done 2026-10-15,
     read-only** (`research/NEWS_COST_VALUE_2026-10-15.md`; nothing changed).
- **The governing brief since 2026-10-14 (evening)** is the user's "MASTER PLAN AFTER THE 500-HOUR EVALUATION",
  which supersedes the post-500h plan's open items and answered its four pending decisions (see the 2026-10-14
  evening entry and its PAUSED note). Before it, the user's "Post-500h Research and Improvement Plan" (Phases 0–6)
  governed:
  - keep v1 frozen as the reference;
  - offline challengers must be registered first, and use development data only;
  - no deployment or shadow track without the user's review;
  - the 2,000-hour checkpoint needs no separate approval.

  The four decisions that were waiting were all answered by the master plan (2026-10-14): the news review (done
  2026-10-15, read-only); one move-size hypothesis after the diagnosis (Phase 4: E035, done 2026-10-15, not a candidate, so the intraday-calibration line is closed); a prospective direction
  shadow track (**running since 2026-10-15**, E034, `research/DIRECTION_TRACK.md`); the EWMA warm-up (Amendment A1).
- **The direction shadow track (E034, since 2026-10-15):** `direction_1h_v1` scored hourly into `shadow_direction`
  (its own tables, never touching the live signal or `move_size_1h_v1`). Readings at 1,000 / 3,000 / 6,500 eligible
  hours (`python -m agent.research.direction_checkpoint`), the verdict only at 6,500 (≈ late July 2027). **Its readings
  are blind (Amendment 1.1): look only at operational counts for it until each reading.**
- **Since 2026-10-17, a separate offline research track:** the user's "SAFE SIGNAL RESEARCH" master plan (Phases 1–8;
  see the 2026-10-17 (later) entry).
  - Phase 1, the data boundary, is DONE (`research/DATA_BOUNDARY_2026-10-17.md`).
  - Phase 2 is DONE: E036 (MS-A) and E037 (D1, D2) are registered and not run.
  - Phase 3 is DONE: both references reproduced bit for bit.
  - Phase 4 is DONE: MS-A NOT_SUPPORTED, D1 INCONCLUSIVE, D2 NOT_SUPPORTED. No follow-up variants.
  - Phases 6 and 7 are DONE and the batch is CLOSED (`research/SAFE_SIGNAL_RESEARCH_REPORT_2026-10-17.md`).
    - No further work on these candidates, and no substitutes.
    - No change to the live or frozen models, and no new experiment.
    - The work is back to monitoring and the registered checkpoints.
  - It never touches the live system, the frozen models, the registered checkpoints or the holdout.
  - All research data is read through `agent/research/snapshots.py`: registered files only, never downloaded.
- **2026-10-20:** the weekly audit, then the user's "POST-AUDIT IMPROVEMENT PLAN" (see the dated entries). F1, a stale
  mutation guard, is repaired, and every commit now checks guard anchors. The full mutation suite caught 166 of 166.
  The evidence assessment is `research/EVIDENCE_ASSESSMENT_2026-10-20.md`. **Done; back to monitoring.**
  - The Anthropic key expires **2027-01-31**, with a calendar reminder on **2027-01-17** (STATUS calendar, read at
    every weekly audit).
  - **No database backup exists** (an unresolved risk in STATUS). The backup tool (`1820d8a`, `docs/ops/BACKUP.md`)
    is PAUSED and inactive by the user's decision (2026-10-21) after the GPG key setup failed. Run no GPG command and
    build no alternative unless the user reopens it.
  - **Direction is now the primary long-term research goal** (the user, 2026-10-20/21). Move size and news continue
    unchanged. The read-only review and ranked roadmap are in `research/DIRECTION_RESEARCH_REVIEW_2026-10-21.md`. Its
    recommendation: wait for the registered readings, and start nothing new without the user.
  - Also open: the proposals in that assessment (P1–P6) and in `docs/ops/observability.md`. None is adopted; start
    none without the user.
- **2026-10-28:** the weekly audit (see the dated entry).
  - Every check passed except the dependency audit on the local `certifi`, which is now fixed locally.
  - Production's `certifi` was then verified by the user, for one run (2026-11-01; `status.json`).
- **2026-11-04:** the weekly audit, Week 45 (see the dated entry).
  - Every check that ran passed, and the mutation suite caught 176 of 176 in a clone with no `data/` folder.
  - Not run, under that audit's brief: the integration suite with its drift check (it writes a scratch schema and
    throwaway roles to production), and anything that opens `data/`. Both await the user's decision (`status.json`).
- **2026-11-13:** the weekly audit, Week 46 (see the dated entry).
  - Every check that ran passed. The first 16 move-size hours outside the calm tercile appeared.
  - Not run, under that audit's brief: the integration suite with its drift check, anything that opens `data/`, and the
    full mutation suite (the policy texts disagree). This week's production package list is not verified. The
    decisions are in `status.json`.
  - Back to monitoring. The next audit is ≈ 2026-11-18.
- **Since 2026-11-14: the trading platform** (the owner's brief; plan and progress in `docs/platform/PLATFORM_PLAN.md`).
  Real-money automatic trading on Firi is approved (principle 10 and the decisions log). Built so far: the execution
  core (`agent/execution`: strategy `rule-1.0`, risk limits, engine, simulated exchange, Firi adapter; 24 tests) and
  the website (`web/`, on fictional demo data). **Not yet live:** no production table, no hourly step, no key.
  The prediction engine, the frozen models, the checkpoints, the holdout and the weekly audits are unchanged.
  - **Since 2026-11-15, the low-frequency redesign** (the owner's brief; `docs/platform/LOW_FREQUENCY_PLAN.md`, E038).
    **Any move to real money is a separate, explicitly approved stage** (the owner's rule, replacing "go live after
    tests" for the first order). Next: the owner's decisions D1–D6 in that plan, then stages L1–L5 (no key, no money),
    and only then the key, the dry run and, on a separate approval, a minimum-size order.
- Other work only for: a real production problem; a security / data-integrity / reliability problem; a
  due scheduled audit; genuinely new live evidence; a registered checkpoint. Otherwise do not create work.
  The freeze is for the current prospective evaluation, not permanent.
- From 2026-09-26 to 2026-10-13 the stage was PRE-500H MONITORING-ONLY (`research/INTERIM_PLAN_PRE_500H.md`,
  complete per `research/INTERIM_PLAN_AUDIT.md`).
- **Read-only reporting layer (2026-09-27, observability only):** `agent/reporting` +
  `docs/api/reporting_v1.md`. It derives the run history, outcomes, statistics and health from the
  existing records, on a server-enforced read-only connection. Nothing in production imports or runs it
  (tested, mutation-guarded), and its figures are never used for tuning, selection or a checkpoint.
- **Private stats website: a SIDE PROJECT (2026-09-27, finished 2026-10-05).**
  - What it is: a PRIVATE READ-ONLY STATISTICS INTERFACE, NOT the trading application. The main system
    always wins any conflict.
  - Docs: `docs/api/stats_access.md` (the boundary and the precise read/write model) and
    `docs/api/stats_website_handoff.md` (the Lovable handoff).
  - Three reporting tables: `reporting_snapshot`, `reporting_runs`, and `reporting_incidents`
    (append-only).
  - Written only by the separate *Reporting snapshot* workflow, after each completed hourly or watchdog
    run: it records failed runs as incidents, then publishes. Neither the hourly workflow nor the
    watchdog is changed.
  - Readable ONLY with SELECT, and since 2026-10-21 ONLY by the Bitcoin AI Control Center's dedicated account
    (`9e021560-…`) in a two-factor (aal2) session, policy `control_center_read`. The old
    `app_metadata.reporting_viewer` flag grants nothing. `anon` reads nothing, and the security check fails on any
    widening, a second permissive policy included.
  - The dashboard is a separate Lovable project, still on fictional data. Connecting it is a separate approval.
  - Its data contract (2026-10-22, documentation only) is in `docs/api/dashboard/`: contract v1, Supplement S1,
    generated TypeScript, fictional fixtures, and a reference JavaScript module that is UNTESTED (never executed or
    compiled).
- The dated **Status** log below is history. Where an older entry says something is open or "not set up",
  the newer entries (and STATUS.md) win.

## Phase 1 (complete): the original scope

Scope: build the **backend**, the **AI agent**, and the **analysis engine** only. No frontend yet — that comes later, built separately in Lovable.

Once running, Phase 1 should operate on its own on a schedule (roughly hourly), without needing the user's phone or computer to be on. Each automatic run should roughly:

1. Collect fresh Bitcoin market data
2. Calculate relevant indicators and features
3. Collect relevant news
4. Analyze all of it
5. Run the scoring system
6. Produce BUY/HOLD/SELL, a confidence level, and an explanation
7. Store the full analysis in a database/log
8. (Later) compare each prediction with what actually happened afterward

## Important Principles

These rules govern every decision in this project. They should not be broken without stopping to discuss it first.

1. **Build the intelligence before the UI** — get the analysis right before worrying about how it looks.
2. **Prioritize data quality** — good data matters more than clever code.
3. **Avoid data leakage** — when testing against old data, the system must never be given information it wouldn't have actually known at that point in time.
4. **Avoid overfitting** — don't tune the system to match old data perfectly; that makes it good at explaining the past and bad at predicting the future.
5. **Log everything important about every prediction** — full inputs, scores, and outputs, every single run.
6. **Make confidence measurable and calibratable, not guessed** — confidence has to be checked against real outcomes over time, never just a number the AI states on its own.
7. **Test every meaningful change against historical data** before trusting it.
8. **Don't assume a signal is good just because the AI's explanation for it sounds convincing** — a persuasive-sounding explanation is not evidence that the call was right.
9. **Keep the architecture modular** — the AI model, data providers, technical indicators, scoring system, news sources, database, and frontend must each be swappable without rebuilding everything else.
10. **Real-money automatic trading only through the separate, capped execution layer** — *replaced 2026-11-14 by the
    owner's decision; until then it read "No real trading".* Orders are placed only by `agent/execution`
    (`docs/platform/PLATFORM_PLAN.md`), on the owner's own Firi account, never above the hard cap in code (NOK 500)
    or the owner's cap (from NOK 150), with the daily-loss and drawdown stops, the kill switch and at most one order an
    hour. The execution layer only reads the prediction record; it never changes the prediction engine, the frozen
    models, the registered checkpoints or the holdout. The signal has no demonstrated predictive value, and the app
    must say so. I never create exchange accounts, handle keys or place orders myself.

## Architecture Decisions Log

_Decisions get added here once they're actually made and approved together with the user — not before._

Phase 1 architecture **approved 2026-09-19**. Full reasoning lives in the approved plan (`C:\Users\aarsn\.claude\plans\jolly-leaping-lampson.md`); this is the durable summary for future sessions:

- **Language**: Python — best-fit ecosystem for data handling, indicators, and AI glue code; no performance need to justify anything else.
- **Scheduling**: GitHub Actions scheduled workflow (hourly, off-peak minute) + a free heartbeat/dead-man's-switch alert (e.g. healthchecks.io) to catch silently-skipped runs. Repo recommended public (unlimited free Actions minutes, and there's nothing proprietary to protect); user may choose private instead — their call.
- **Market data**: Binance public API (primary) + CoinGecko (automatic backup). The plan originally had these the other way round; swapped during the build because CoinGecko's free tier gives no true per-hour volume, and volume is a required analysis category. Binance is reached via its public data mirror (`data-api.binance.vision`) first, because the main API refuses US addresses and GitHub's job runners are US-based. Price data is critical enough to need a fallback: missing it blocks the whole hourly run.
- **News**: Free RSS feeds from reputable outlets (e.g. CoinDesk, Cointelegraph). CryptoPanic's API turned out to be paid-only now (checked, not assumed). Headline + short snippet only, no full-article scraping; de-duplicate stories that appear on multiple feeds.
- **Database**: Supabase (hosted Postgres) — reachable from a cloud job, comfortably covers Phase 1 data volume on the free tier, and is the natural fit for the future Lovable frontend. Watch item: free projects auto-pause after 7 days idle; hourly writes should prevent this, but verify in practice during the first couple of weeks.
- **AI**: Claude, used in exactly two narrow, structured calls per run — never a free-roaming autonomous agent. (1) News headlines → a structured sentiment/relevance score (Haiku 4.5). (2) Final plain-English explanation, generated *after* the decision is already made by deterministic scoring — it narrates the result, it never judges or restates confidence. Estimated cost: well under $10/month at hourly cadence. *(Measured since 2026-09-23: ≈ $11–14/month with news volume; the user accepted ~$12, flagged above $15.)*
- **Confidence**: calculated from (a) agreement between category scores and (b) data completeness — never AI-guessed. Individual components are logged, not just the final blended number. Labeled explicitly as "a consistency/completeness estimate, not yet a calibrated probability" until enough real outcome history exists to actually calibrate against.
- **Indicators library**: pandas-ta-classic (the actively maintained community fork; the original pandas-ta looks at risk of going unmaintained).
- **Chart patterns**: simple deterministic rules only in Phase 1 (e.g. moving-average crossovers, higher-highs/higher-lows structure) — no image-based pattern recognition yet.
- **Backtests are technical-only and never touch the predictions table.** RSS has no archive, so past news is unknowable; backtests run with news absent (weight 0) and are labeled as such — not directly comparable to live runs. Results go to CSV files under `backtests/` (git-ignored), keeping live data pure. The no-lookahead rule is enforced by construction (each hour sees only `bars[:i+1]`) and checked by `tests/test_point_in_time.py`.
- **Outcomes record raw prices and returns only.** Whether a signal was "right" is decided at analysis time (which horizon, what threshold, vs. buy-and-hold), never by the tracker. Horizons: 1h, 24h, 168h.
- **Module map & build order**: see the full plan file — 13 build steps from project skeleton through to scheduled go-live, each module with a narrow, swappable interface (settings, market data, indicators, patterns, news, scoring, AI, decision/confidence, database, orchestrator, backtest runner, outcome tracker).
- **Future execution (recorded 2026-09-26 on the user's instruction): NOT ACTIVE.** The long-term goal of automatically executing BUY/HOLD/SELL decisions is written down, verbatim, in `docs/FUTURE_EXECUTION_ARCHITECTURE.md`. It must be a separate layer from the prediction/research engine (paper trading first, risk controls, audit log, independent kill switch), designed and tested only after the current prospective validation and safety work. Nothing of it is implemented; principle 10 remains binding. *(Superseded 2026-11-14, next entry.)*
- **Execution approved (2026-11-14, the owner's decision, after the evidence in `docs/platform/PLATFORM_PLAN.md`
  section 2).** Real-money automatic trading on the owner's **Firi** account (BTC/NOK), through `agent/execution`: a
  separate layer that only reads the prediction record. Strategy `rule-1.0` (section 3.1 of the plan): target exposure
  instead of flips, volatility and move-size sizing, confidence disabled (uninformative), a no-trade band, a 6-hour
  minimum holding time, at most 4 trades in 24 h, a data-quality veto, a daily-loss stop (10%), a drawdown stop
  (30%), a kill switch, a hard cap of NOK 500 in code and the owner's cap from NOK 150. **Going live is approved after
  tests**: the production tables and the hourly step are added once the tests and a no-order dry run pass, and the
  first real order is a minimum-size one the owner watches. The owner creates the Firi key (no withdrawal right:
  Firi forbids it through the API) and stores it as a secret. A website (PWA, `web/`) shows everything, in light and
  dark, at NOK 0 of extra cost. The weekly audits continue, extended to the execution layer.

## Status

- Phase 1 plan approved 2026-09-19. Implementation started same day.
- Built and tested against real live data: market data (Binance primary, CoinGecko backup), indicators, chart patterns, news (RSS), scoring, and the decision/confidence step. Verified end-to-end with `run.py`. Committed locally to git (not yet pushed to GitHub).
- Implementation refinement vs. the original plan text: **Binance is the primary price source, CoinGecko is the backup** (swapped from the plan's initial framing). Reason found while building: CoinGecko's free OHLC endpoint doesn't actually include volume data, and volume is one of the required analysis categories. Binance's public endpoint gives true open/high/low/close/volume directly. Both sources are still used, exactly as planned — just swapped which one leads.
- AI module and database are now built and working end-to-end. First real prediction saved to Supabase 2026-09-19. Anthropic API key and Supabase connection both live in `.env` (git-ignored).
- Lesson worth keeping (rule 8 in action): the first AI-written explanation confidently described "agreement" as covering all five categories, when it actually covers only the independent ones. The prompt in `agent/ai/explainer.py` now states precisely what each confidence component measures and passes each category's independence flag. A convincing explanation was wrong about our own math — worth re-checking whenever the explainer prompt or confidence formula changes.
- Outcome tracker, backtest runner (with point-in-time guard test), and the GitHub Actions hourly workflow (`.github/workflows/hourly.yml`, runs at :17 past each hour; *since 2026-09-20 dispatched at :12 by Supabase, with GitHub's own slots at :07/:22/:37/:52 as backup*) are built. First real outcome row recorded 2026-09-19.
- First 30-day backtest of scoring v0.1.0 (2026-08-20 → 2026-09-19, technical-only): **no measurable edge.** BUY hours averaged +0.33% over 24h vs. +0.33% for all hours; SELL hours averaged +0.52%. Expected for a first formula. Do not tune weights against this window (rule 4) — collect live outcomes first, and keep a held-out period untouched when tuning does begin.
- **Live since 2026-09-19 12:20 UTC.** Code is on GitHub at `ja-284/Bitcoin-AI-Agent` (public, branch `main`); secrets ANTHROPIC_API_KEY and DATABASE_URL are set; the first manual run from GitHub's servers succeeded (42s) and wrote prediction #2. The schedule fires at :17 past each hour.
- Phase 1 scope is complete. The signal itself is NOT good yet (see backtest above) — "live" means the measuring instrument is switched on and collecting real outcomes, not that the analysis is finished. Improving the scoring is the next phase, done against accumulated live outcomes + a held-out period, never against a single backtest window.
- Watch items for the first weeks: (1) confirm scheduled runs actually fire (Actions tab; GitHub can delay or skip) — optional heartbeat via healthchecks.io + HEARTBEAT_URL secret not yet set up *(set up and verified 2026-09-25)*; (2) confirm Supabase doesn't auto-pause; (3) GitHub disables scheduled workflows on public repos after 60 days with no commits — any commit resets the clock, and GitHub emails a warning first.
- An older branch `claude/sleepy-fermat-wmrosq` on GitHub (2026-09-18, a first CLAUDE.md from a web session) is superseded and can be deleted.
- **E001 (2026-09-19): scoring 0.1.0 has no measurable predictive value.** 68,619 replayed hours, 2017 → mid-2025, five horizons, pre-registered criterion not met anywhere: no edge beyond buy-and-hold drift, direction accuracy 47–50% on acted hours (below always-UP), sign flips year to year, and the confidence heuristic is uninformative (stated 0.7–0.9, observed ≈ 0.48 in every bucket). **Do not tune 0.1.0's weights or thresholds.** Details: `research/results/E001/summary.md`.
- **Scheduling (2026-09-19/20):** GitHub's own cron ran 2 of 8 slots on day one; with four slots/hour it covered ~9 of 11 hours overnight. **Fixed 2026-09-20 08:12 UTC:** Supabase `pg_cron` + `pg_net` posts to GitHub's `workflow_dispatch` API at :12 each hour (token in Supabase Vault, `docs/ops/external_trigger.md`); first dispatched run started within 1 second and succeeded. GitHub's own four slots/hour remain as backup. If runs stop, check `cron.job_run_details` and `net._http_response` in Supabase first (a 401 there means the token is wrong/expired). The GitHub fine-grained token `supabase-dispatch` **expires 2027-09-20 — regenerate and re-store it before then.** Healthchecks.io heartbeat still not set up *(set up and verified 2026-09-25)*.
- **2026-09-19 evening — correctness phase (pipeline 0.2.0).** Inspection report found and the fixes addressed: GitHub skipped 6 of the first 7 hourly slots (now two slots/hour + self-check + watchdog); news leaked past the reference candle's close (now an explicit `cutoff_at`, news limited to it, undated items excluded); backtest outcomes were found by row count not timestamp (fixed; gaps → unavailable); backtest used a growing window unlike live (fixed: exactly 250 bars); fallback volume was scored on a rolling-24h figure (now unavailable); no candle validation (added; gaps flagged, never filled); outcome tracker guards and `unavailable` status. Full list in `CHANGELOG.md`. 43 tests. Predictions 1–4 are pipeline 0.1.0 (news not cutoff-limited).

**2026-09-22 (evening) — E018, the first of the master plan's sections 14-19 (signal discovery / ablation / redundancy / "how many signals?").** Applied to the only model that ever passed a pre-registered test, the 1h move-size model: 48 variants, 27 folds, 54,472 out-of-sample hours, every variant scored on identical rows (`agent/research/feature_count.py`, `research/results/E018/`). **Three findings. (1) One of the nine inputs is arithmetic, not information:** after the log transforms `vol_ratio_24_168` = `rv_24` − `rv_168` exactly (1.0e-15 over 51,053 hours), so `move_size_1h_v1` has **eight** independent inputs; dropping the redundant one moves validation Brier by +0.0045% relative. **(2) The model is over-featured:** six features reach 99.4% of the best validation skill, four reach 95.6%; ablation costs are volatility −61%, trade intensity −18%, calendar −6% of skill; coefficient signs are stable. **(3) My pre-registered decision rule was the wrong instrument** — it used a *paired* bootstrap SE, which shrinks as fast as the difference it measures, so it answered k = 9; the classical unpaired one-SE rule answers k = 4. The pre-registered answer is recorded as primary and the defect is recorded with it (never silently re-decided). **Nothing that runs was changed** — the frozen artefact keeps all nine inputs and keeps running in the shadow record, because the smaller sets are not better (only indistinguishable in practice and slightly worse in point estimate) and swapping would reset the only prospective evidence this project will ever have. Timing note for the user: if the model is ever to be simplified, the cheapest moment is while the prospective record is short. Incidental but valuable: the nine-feature run reproduces E013 to the digit from an independently written evaluation path. 234 tests. **E019 (same evening, master plan sections 24-25): the move-size model was measured for the first time against a rule that needs no fitting** — "what share of recent hours moved more than 0.25%?". Seven candidates on identical validation rows. The honest non-fitted baseline is strong (a 24h EWMA reaches 40% of the model's skill with zero fitting), but the model clears both pre-registered bars comfortably: skill +0.098 vs +0.040, **2.47x**, paired Brier difference +0.01459 [+0.01261, +0.01652]; giving the simple rules the incumbent's own Platt calibration changes nothing (2.33x). **The model's complexity is now defended rather than assumed.** Standing consequence: every future move-size result must be reported against the EWMA rule too — E012's base-rate comparison set the bar far too low. 241 tests. **E020 (sections 24-25): a fancier model does not help.** Three families, settings fixed in advance, run once each on identical rows. Gradient-boosted trees reach 1.04x the logistic's validation skill — paired interval excludes zero (+0.00093 [+0.00006, +0.00178]) but the practical bar of 1.10x fails, so the recorded verdict is *statistically better, practically equivalent*. A logistic with 21 squared/product terms reaches 1.01x and **fails calibration** (worst bucket 0.054), which disqualifies it regardless of Brier. **The logistic stands**, and "should we use a fancier model?" is now a pre-registered NO rather than an assumption. 247 tests. **Backend contract v1 built (sections 39/52):** `agent/api/state.py` + `docs/api/contract_v1.md` — read-only, not yet wired to anything. It is the single place that decides what the backend SAYS about itself, and it enforces one rule: a number that is not a validated probability must not be able to look like one. Every quantity is `{value, kind, is_probability, meaning}`; the signal always carries "no demonstrated predictive value"; an unavailable category is distinguishable from a neutral one; a test walks the whole structure and asserts the only probability-flagged field is the calibrated move-size one. Staleness is now defined once (`agent/healthcheck.check`) and called by the self-check, the watchdog and the contract. **Transport deliberately not decided** — recommendation is to have the hourly job write the state into a one-row table (see the doc). 266 tests. **Readiness gate revision 2 (same evening):** the master plan's 22 categories scored individually in `docs/research/readiness_gate.md` — **19 PASS, 3 PARTIAL, 0 FAIL, 0 UNKNOWN**. The three PARTIALs are the heartbeat (user, 5 min), the least-privilege DB role (user, 10 min) and prospective monitoring (nobody's — it needs 500 elapsed hours). Feature redundancy moved UNKNOWN → PASS (E018) and model behaviour → PASS (E019/E020). **"Backend finished" is NOT claimed**; the honest statement is *ready to be built against, not finished*, and the signal still has no demonstrated predictive value. **E019's reference is now wired into the weekly report (pre-committed):** every future judgement of the live shadow record is scored against the no-fitting 24h EWMA rule on the same hours, using the same function the experiment used, so the monitoring and research references cannot drift apart. **First reading — a watch item, not a finding:** over the first 18 prospective hours the model is BEHIND the reference (Brier 0.2574 vs 0.2258) where development said it should be ~2.5× more skilful; large moves occurred in 33% of those hours vs ~47% in development and the model kept stating 0.47–0.55. **n = 18; intervals need 192.** Recorded in `research/ROADMAP.md` so it can neither be forgotten if it persists nor treated as a finding if it vanishes. Read at the 500-hour checkpoint. Nothing changed. 270 tests. **E021 (section 20; pays the 2026-09-19 debt "threshold fixed-% vs volatility-scaled to be tested, not assumed"): the fixed target stands.** Fixed 0.25% vs 1.0× the median of the last 720h of completed returns, identical rows/folds/features. Scaled wins stability enormously (yearly positive rate 0.476–0.508 vs the fixed target's **0.336–0.676**) and calibration (ECE 0.012), but fails predictability (skill 0.074 vs 0.098 = 0.75×, bar 0.90×) and ties on ranking (ρ 0.338 vs 0.340, failed by 0.002). **The real finding is the decomposition:** the E019 reference scores +0.0398 against the fixed target and **+0.0003 against the scaled one**, while the model scores +0.0983 and +0.0736 — so most of the model's apparent skill is knowing the volatility *level* (free from an EWMA) and roughly +0.074 is its own *within-regime timing*. Describe the deliverable that way from now on. Also gives the 18-hour watch item a mechanism (a fixed bar changes meaning when the market calms) — a mechanism, not evidence. 277 tests. **E022 (exploratory, follows E021): the model's own contribution may be TRADE INTENSITY, not volatility.** E018's machinery re-run against the volatility-scaled target (level removed from the question): the volatility group's ablation cost collapses **61% → 14%**, trade intensity becomes the largest at 23%, the first pick flips from `tr_mean_14_rel` to **`trades_rel_168h`** (88% of the nine-feature skill from one input), and the absolute-volatility coefficients REVERSE sign. All 3 pre-registered predictions held. **Nothing adopted.** **New binding caveat — VALIDATION WEAR:** 20 experiments had examined the validation period before E022, so validation results are now hypothesis-generating, not confirmatory; the sealed holdout is the only clean arbiter left; and any future claim that something works must state how many experiments had already seen its data. 286 tests. **Observability review done (`docs/ops/observability.md`):** every failure handler in the live path audited against "a failure must never be indistinguishable from a real observation". Found one gap — a *partial* news failure (one feed down) still produced a number and was invisible; now surfaced in the contract (`sources_used`/`sources_total`), counted in the weekly report, and covered by tests. Never occurred in 69 live runs, which is why it needed a test not a watch. Deliberately NOT done: weighting news by source coverage (would change live scoring for an effect that has never happened). **The one real remaining gap is not code:** every alarm lives inside GitHub, so GitHub going quiet looks like success — the heartbeat step is written and inert, waiting on the user's secret. 290 tests. **Schema-mismatch guard added** (§30's last untested failure): `assert_schema_current()` runs before any write — schema 3 is what added the CHECK constraints and append-only triggers, so an older database would accept rows the code believes impossible. Verified against the live database before committing (0.5s, 3 = 3). It caused an immediate regression worth remembering: five orchestrator tests started opening real DB connections and still passed locally because `.env` works — **CI now runs the suite with a deliberately unreachable `DATABASE_URL`** so that can never pass unnoticed again. 292 tests. **Watch-item update (same evening): it largely dissolved on a larger sample.** The E019 reference comparison was extended to the *paper* record (all 82 live hours, not just the 18 the shadow covers). There the model is **ahead**: Brier 0.2058 vs 0.2192 (−0.0134 in its favour), skill +5.0% vs −1.2%, in a period where large moves happened in 32% of hours. The 18-hour reading was noise, which is exactly what the watch item was written to be able to show. Qualifications recorded: the 18 are a subset of the 82 (more data, not independent confirmation) and the paper record is after-the-fact (fine for comparing two models on identical rows, not prospective evidence). **Still read at the 500-hour checkpoint.** **PAUSED 2026-09-22 ~20:15 UTC.** Tree clean, `main` = `origin/main` at `9c60010`, 296 tests pass with no database reachable, holdout sealed, live system healthy. The schema guard (`2cef624`) is **verified in production**: the 19:00 UTC prediction was written at 20:12:38 by `0732a10`, with its shadow row and no errors — nothing from today is left unobserved live. **First thing on resume:** wire `python -m agent.api.publish` into the hourly workflow (exact YAML in `docs/api/contract_v1.md`; left unadded on purpose so it can be watched on the next run). Full resume note in `research/ROADMAP.md` → "Paused 2026-09-22".

**2026-09-23 — security finding, schema 4, migration entry point (under the master-plan addendum: exit gates, hard vs soft gates, validation wear enforced, security first).** Supabase's advisor flagged RLS off on a table; investigation found **all six tables** readable AND writable through Supabase's public API by anyone holding the project's anon key (RLS off, full privileges for `anon`/`authenticated` via Supabase's default privileges). **No sign in the data of any outside write** (91/91 hours, none future-dated, every commit stamp known); whether anything was *read* is **UNKNOWN** until the user checks Supabase → Logs → API. Neither the project hostname nor the anon key appears anywhere in the repo or its history. **Closed** with two independent layers in every schema file (RLS on, no policies; API roles' privileges revoked), proven by behaviour (48/48 anonymous probes refused) and per layer on real Postgres; the watchdog runs `python -m agent.database.security` every 3h. **Schema version 4**, applied database-first then code, after the schema guard was changed to require *at least* the code's version (exact equality made every migration a failure window; migrations are additive). **My 2026-09-21 security audit had missed this** — the readiness gate carries a dated correction: Security was really FAIL until today. Found while fixing it: the shadow step re-applied its schema DDL every hour and the documented fresh-database command built only one of three schema files — now `python -m agent.migrate` is the only way to change the schema and the hourly job runs no DDL. The least-privilege role's SQL was wrong twice (no policies; then an UPDATE policy without WITH CHECK that would have refused every shadow grading) — it now lives in `docs/ops/least_privilege_role.sql`, proven by an integration test that runs every job write path as a throwaway restricted role and fails on the buggy policy. Readiness: **RELEASE CANDIDATE, not FINAL** — every hard gate PASS; open: heartbeat (user), least-privilege role (user, now ready), API-log check (user, UNKNOWN), prospective monitoring (calendar). 335 unit tests with no database reachable, 14 integration tests.

**2026-09-23 (afternoon) — hardening close-out.** The migration entry point is **verified in a scheduled run** (GitHub's 15:09 UTC slot: prediction + shadow row, every step green, 0 shadow errors). **E024** measured the live checkpoints' own error rates before the data exists (E013's 5,000-hour bucket rule fails a perfectly calibrated forecaster 8% of the time; the 18-hour watch item was a one-in-four event); no rule changed. **E023** registered this week's validation-generated findings (E018–E022) as secondary hypotheses for the sealed holdout, made testable and dry-run on validation; **E014 amended while sealed** (it still named scoring 0.1.0; live is 0.2.0) and the script refuses an unregistered scoring version before loading a candle. Holdout readiness: **NOT READY** (prospective monitoring ~37 of 500 hours); stays sealed. **Mutation testing (`tools/guard_mutations.py`): 28 of 28 guards caught in one pass, both controls held**; round two had found two real gaps (the historical replay behind E001/E017 could read a candle from the future without any test noticing; E023 could train its compared models on different rows), both closed with tests proven to kill them. **`python -m agent.api.publish` now runs every hour** (last real step, cannot fail the job) — verified at the 16:12 UTC run together with the cost record (every step green, snapshot describing the 15:00 hour, `ai_usage` present). **The AI cost is measured, not estimated:** every run records the API's own token counts in `run_meta.ai_usage` (missing figures = `usage_unavailable`, never zero); the weekly report prices them against a dated list-price table in `weekly_report.py` (Haiku 4.5 $1/$5, Sonnet 5 $2/$10 per million tokens, 2026-09-23). First real reading at 56 headlines: **$0.0164 a run ≈ $11.80 a month** (the old $0.02/$15 estimate was a little high); the news-cost decision stays the user's. Operational note: GitHub's unauthenticated API allows 60 requests an hour — when waiting on a run, poll the database, not GitHub. 368 unit tests.

**2026-09-23 (evening) — security review completed on the user's instruction.** Supabase API logs checked by the user: nothing in the retained window (Free plan keeps 1 day, so ≈ the last 19 h of the exposure); **2026-09-19 → 09-22 ~18:00 is UNKNOWN permanently** — never write "not read". **Root cause closed:** Supabase's default privileges granted every NEW object in `public` to `anon`/`authenticated` (24 standing grants); `agent/database/schema.sql` removes the rule for the owner role, applied live (24 → 0), proven live in a rolled-back transaction and with a control on real Postgres. This reversed the morning's recorded "default privileges left alone" decision, with the reason recorded. **Detector** now also fails on API-readable views (views ignore RLS), functions callable at `/rest/v1/rpc`, and default grants; Supabase-owned rights it cannot revoke are NOTES. **Cannot be closed by this project (tried; Postgres refused):** `anon` holds full rights on `net.http_request_queue` (the dispatch request, GitHub token included, sits there for seconds) and EXECUTE on `net.http_post` — reachable only if `net` is in Dashboard → Project Settings → API → *Exposed schemas* (default no). **That setting is UNKNOWN until the user checks it — the single remaining control over `net`.** No secret in stored query texts (the one token-shaped match is the setup script's placeholder, proven ≠ the Vault token). Heartbeat: the user tried healthchecks.io and it did not work — deferred by the user; the `HEARTBEAT_URL` GitHub secret is NOT set (step shows *skipped*). A `HEARTBEAT_URL` line exists in the local `.env` (value never read). 375 unit tests, 18 integration tests, mutation testing 31 of 31. **Later the same evening:** the least-privilege switch is now *checkable* — `python -m agent.database.role_check` compares the live `bitcoin_agent` role with `docs/ops/least_privilege_role.sql` (expectations parsed from the file itself; prints `NOT READY` until the user creates the role), and every prediction records the role that wrote it (`run_meta.db_role`, stamped by the INSERT itself via `current_user`). Heartbeat steps hardened (`continue-on-error`; a failed run sends healthchecks.io's `/fail`), inert until the secret exists. News cost **decided by the user: keep at ~$12/month, monitored** — the weekly report flags a projection above $15. Two report counting fixes: shadow coverage uses the due-hours rule; the news-evaluation counter counts only hours with a *usable* news score (the 17 failed-scoring hours no longer count). The watchdog is GitHub-scheduled and ran only 3 of 8 slots in a day (its checks passed, including the first security check from GitHub). Prospective shadow hours: 42 of 500 (2026-09-23 19:55 UTC). 397 unit tests, 19 integration tests, mutation testing 34 of 34. **Live checkpoints prepared** (`agent/research/live_checkpoint.py`; fixed-prefix rule, E024's pass rules, regime terciles frozen from development data — three clarifications in `research/LIVE_EVALUATION.md` dated before any checkpoint data). **PAUSED 2026-09-23 ~20:15 UTC** — `main` = `origin/main`, tree clean, 415 unit tests, mutation testing 36 of 36, holdout sealed; `db_role` and `ai_usage` verified live on the 19:00 prediction. **First thing on resume:** confirm the hourly runs after the pause are green with both heartbeat steps *skipped* (the heartbeat workflow change `d71c09f` was pushed at the pause and not yet seen in a scheduled run — if a run failed to start, revert it first). Full resume note: `research/ROADMAP.md` → "Paused 2026-09-23".

**2026-09-24 — resumed; the pause verified; E025.** Since the pause: 21/21 hours, 38/38 GitHub runs green, both heartbeat steps *skipped* as designed (heartbeat workflow change verified), 3/3 watchdog runs green with the widened security check, integration + drift 19/19, parity 114/114, cost ≈ $13.13/30 days (rising with headline volume; flag at $15). **User-owned items checked, none done:** heartbeat secret not set; `bitcoin_agent` role absent; Exposed schemas UNKNOWN. **E025 (planning, read the news score only — never an outcome):** at 500 usable hours the news test can only detect ρ ≥ 0.125 at 1h (0.27 at 6h, 0.42 at 24h); ρ = 0.05 at 1h needs ~3,140 hours. **Registered design for roadmap 8.6:** 1h primary; 500 h = first look, no verdict; verdict from 3,140 h; 6h/24h descriptive. **Side finding:** the 48h block-bootstrap interval gives ~9% false positives at 500 hours (nominal from ~2,000); intervals below 2,000 hours are now labelled optimistic in the weekly report — no checkpoint rule changed. I first told the user the 10% "did not hold up" on the strength of one 600-record check; pooling both independent seeds says ~9% — corrected in the same session. 424 unit tests, mutation testing 38 of 38. **PAUSED 2026-09-24 ~17:45 UTC** — tree clean, pushed, holdout sealed, live healthy. **First thing on resume: the *Exposed schemas* check with the user** (Supabase → Project Settings → API; expected only `public`, `graphql_public`), then the usual overnight verification. Resume note: `research/ROADMAP.md` → "Paused 2026-09-24". **Later 2026-09-24:** *Exposed schemas* confirmed by the user (`public`, `graphql_public`) — "critical security" PASS without condition. Least-privilege setup reduced to one command the user runs themselves, `python -m agent.database.setup_role` (generates the password; sends only a SCRAM verifier, because `CREATE ROLE ... PASSWORD 'plain'` would sit in `pg_stat_statements`; tests the login; puts the new connection string on the clipboard) plus `python -m agent.database.try_connection` (hidden prompt). **2026-09-25 status check:** 21/21 hours, 40/40 runs, 4/4 watchdog, 0 shadow errors, parity 135/135, 84 of 500 prospective hours (checkpoint ≈ 2026-10-12); shadow/live separation now a tested guard; the AI-cost rise is the weekday/weekend news cycle (weekends ~16–20 headlines, weekdays 55–72), so weekday-only projections over-state a month (≈ $12 expected) — the report now says "partial week". Least-privilege role and heartbeat still OPEN (user). 441 unit tests, 42 mutation guards. **2026-09-25 evening — both done by the user.** Least-privilege: `setup_role` run by the user (from `C:\Users\aarsn\bitcoin-agent` — note a second, non-project folder `C:\Users\aarsn\Documents\bitcoin-ai-agent` exists and has no `.venv`), `role_check` OK, `DATABASE_URL` secret switched; **the 19:12 UTC run wrote as `bitcoin_agent`** (prediction, outcome insert, shadow insert, shadow grading, publish — all green). The local `.env` keeps the owner role (migrate, weekly report, integration tests). **Readiness row 17 Security: PASS.** Heartbeat: healthchecks.io check (1 h period, 30 min grace), secret `heartbeat_url` (case-insensitive = `HEARTBEAT_URL`); the 19:12 run's ping step ran (*success*) — row 16 moves to PASS when the ping is seen on healthchecks.io (the step is `continue-on-error`, so GitHub's green does not prove delivery). Still to observe: the first watchdog run as `bitcoin_agent`. **Heartbeat VERIFIED by the user** (green on healthchecks.io, 19:13 UTC ping received) — readiness now **21 PASS, 1 PARTIAL** (row 21, prospective monitoring, by the calendar). The drift check now builds its copy from the schema files **plus** `least_privilege_role.sql` (the live `bitcoin_agent` policies would otherwise read as drift) and proves a hand-made policy still shows; 22 integration tests. Runtime re-measured: job 74–79 s (median 87 s incl. GitHub queue), under a tenth of the budget. **From 2026-09-25 the backend is in the prospective-validation stage (user instruction): no new features, models, indicators or architecture for activity's sake; monitor, audit, and evaluate the 500 / 2,000 / 5,000-hour checkpoints exactly as registered; a strong checkpoint triggers a strict final readiness audit, never an automatic "finished".**

**2026-09-26 — ACTIVE PLAN: `research/INTERIM_PLAN_PRE_500H.md` (the user's pre-500h interim execution plan). Every session starts there and at `docs/ops/STATUS.md` (+ `status.json`), the operational status for unattended running.** Predictive path frozen; prospective outcomes are observations only; no frontend, no ML, no busywork; priority A live health → B security → C reliability → D observability → E performance (evidence only) → F research integrity. Done today: 14/14 overnight hours all written by `bitcoin_agent`, 25/25 runs, heartbeat ping on every run, 2 watchdog runs green after the switch; the watchdog now also runs `python -m agent.database.role_check --connected` (fails unless the jobs connect as `bitcoin_agent` with exactly its proven rights — proven to fail as the owner); storage 16.6 MB of 500 MB (~15 MB/month); staleness alarm proven to fire. 103 of 500 prospective hours; checkpoint ≈ 2026-10-12. 444 unit tests, 43 mutation guards. **Later 2026-09-26:** the watchdog **verified under `bitcoin_agent`** (11:42 UTC run, every step green including the new role check); full mutation run 43/43; the chain candles → inputs → probability verified for all 106 stored shadow hours (weekly report checks inputs vs research; every checkpoint states probability reproducibility); first drift flag (outcomes: a calmer live market, 34% vs 47.5% large-move hours; pipeline ruled out) → **E026** (pre-registered, development data): the model family was calibrated in calm markets historically, so a *persistent* live calm-market over-prediction would be a genuine deviation — watch item for the registered checkpoints, never tuned. 455 unit tests, 44 mutation guards. **Afternoon (the plan's own audit, `research/INTERIM_PLAN_AUDIT.md`):** B1 actions pinned to SHAs, B2 dependency audit (0 known vulnerabilities), K1 checkpoint command proven end to end. **E027:** good overall calibration hides offsetting intraday miscalibration (nights over-stated +0.047/+0.022, US session 12–18 UTC under-stated −0.022/−0.057) — the 2,000 h slices are read against these offsets, not zero. **E028 (research-only): a second calendar harmonic does NOT remove it** (worst block 0.057 → 0.064 on validation) — negative, nothing adopted. **E029 (H1, research-only): a CUSUM calibration-drift detector cries wolf on the family's own development record** (0.716 alarms per 1,000 h vs 0.196 for a calibrated control) because the family's calibration wanders in multi-week runs ~3–4 times a year; it would catch a persistent 0.10 offset in ~a week, 0.05 in ~two weeks. Not used, never wired. Context for the E026 watch item: a few weeks of live over-statement is ordinary for this family — only the registered 2,000/5,000 h checkpoints judge persistence. Every section of `research/INTERIM_PLAN_AUDIT.md` is now COMPLETE or CONTINUOUS; the remaining work before 500 h is the session loop. 473 unit tests. **Evening: final documentation and consistency pass → PRE-500H MONITORING-ONLY MODE** (see the top of this file). `docs/ops/STATUS.md` now has one dated snapshot whose figures name their source commands, kept in agreement with `status.json` and the code by `tests/test_status_docs.py`. `research/LIVE_EVALUATION.md` gathers the 500-hour procedure in one place, and E026–E029 are recorded there as context with no rule changed. Stale "open"/"not set up"/version statements were corrected. The user's long-term execution goal is recorded as NOT ACTIVE in `docs/FUTURE_EXECUTION_ARCHITECTURE.md`. Mutation run 45/45 (both controls held); 480 unit tests; 110 of 500 prospective hours (15:45 UTC).

**2026-09-27 — read-only reporting layer (the user's request; observability only, no UI).**
- **What exists:** `agent/reporting` (`python -m agent.reporting latest|runs|run|statistics|health|all
  [--at] [--pretty]`) and `docs/api/reporting_v1.md`. It covers the latest run, paged run history, one
  run in detail, outcomes per registered horizon (graded / pending / overdue / unavailable),
  direction-signal statistics next to "all hours" (never called performance), the shadow model's running
  calibration and breakdowns, and system health.
- **How it reads:** everything is derived on demand from the existing records, with no new table, no
  scheduler and no workflow step. The SQL is SELECT-only, on a connection the server holds READ ONLY
  (fails closed). Postgres refuses INSERT, UPDATE and CREATE through it even as the owner role
  (integration test).
- **No leakage:** every view is computed "as known at" a moment, and a test rewrites everything recorded
  later and requires the earlier view to be unchanged.
- **No drift, no verdicts:** the move-size figures reuse the registered checkpoint's own selection and
  statistics, but its pass flags are withheld and every figure carries its sample label.
- **Isolation:** nothing in production, research, tools or workflows imports or runs it (tests), and it
  imports only reviewed names. 11 new mutation guards, 11/11 caught, controls held (56 in total).
- **Found while building it:** the incident's missing shadow hours are **7**, not 8. The 11:00 row was
  written 76 s before its outcome candle closed, so it is prospective. Corrected with dated notes; nothing
  the checkpoint counts changes.
- **Not done, on purpose:** any access path from a phone. The public API stays closed, and the
  recommended future design is written in the doc.
- 502 unit tests; 127 of 500 prospective hours (08:10 UTC).

**2026-09-27 (later) — private stats access prepared (the user's request; no website built).**
- **Design (the safest found):**
  - two derived-cache tables, `reporting_snapshot` (the `all` document) and `reporting_runs` (one row per
    hour), filled by `agent/reporting/publish.py` from the reporting layer's own functions (nothing
    recomputed);
  - a separate *Reporting snapshot* workflow triggered when an hourly run completes: no schedule, runs
    only the publisher, holds only the database secret; `hourly.yml` is unchanged;
  - `bitcoin_agent` may additionally write only those two caches (`least_privilege_role.sql`, 19
    policies; the watchdog's role check verifies exactly);
  - readable ONLY with SELECT by a signed-in Supabase Auth user with the owner-set claim
    `app_metadata.reporting_viewer = true` (users cannot edit app_metadata); `anon` gets nothing.
- **Checks:** the security check's empty allowlist became this exact surface, and it fails on `anon`, a
  second privilege or policy, or any other condition. The publisher refuses holdout-dated hours.
- **Rollout order** (so the watchdog never saw an unknown state for more than seconds): detector pushed
  first (`5df5d0c`), then `python -m agent.migrate` live (schema version stays 4; the live job needs
  nothing new), then the job role's cache rights applied live together with the push of the rest.
- **Proven on real Postgres acting as the API roles:** the viewer reads; `anon` is refused; five
  non-viewer tokens (including a self-set `user_metadata` flag) see 0 rows; 17 write, create and
  record-read attempts by the viewer are refused; five widenings are all reported by the check.
- **Not done, on purpose:** the website, the viewer account (owner's steps, `open_user_actions.md`
  item 6), any other exposed object.
- **Verified live:**
  - The 10:12 UTC hourly run (unchanged) completed, and the *Reporting snapshot* workflow started from it
    at 10:13:11 and published at 10:13:39: the `all` document (health ok) and 184 run rows. Nobody else
    has ever written these tables.
  - The role check shows `bitcoin_agent` holding exactly the proven file, and the security check is OK
    with the one surface.
  - The integration suite passes 35/35, including the live-drift check.
- **Two things caught on the way (both fixed):**
  - A failed grant script was hidden by `| tail` in a chained command, so the push went first. The
    role file and the live role disagreed for 11 s, and nothing ran in that window.
  - Integration tests leaked a probe connection when the reporting modules were first imported inside a
    patched fixture. They are now imported at collection.
- 528 unit tests; mutation guards 66, with all 21 on this boundary caught, including 10 new ones;
  129 of 500 prospective hours (10:14 UTC).
- THIS IS A PRIVATE READ-ONLY STATISTICS INTERFACE, NOT THE TRADING APPLICATION.

**2026-10-05 — back after a week away; the stats website backend finished (the user's side-project brief).**
- **The week (2026-09-27 10:00 → 2026-10-05 18:05 UTC), from the live record:**
  - 199 of 199 hours recorded, all Binance, all written by `bitcoin_agent`, 0 timestamp-rule violations.
  - GitHub: 351 hourly runs succeeded, 0 failed, 1 superseded backup slot was cancelled; 32/32 watchdog
    runs green; 351 reporting publishes.
  - One degraded hour: 2026-09-29 13:00, an AI provider server error, so news was left out and no
    explanation was written, visibly marked. 0 shadow errors.
  - The AI cost's first full measured week: $0.0135 a run ≈ $9.75 per 30 days.
  - Weekly audit (overdue): 0 known vulnerabilities, parity 379/379, drift flags descriptive (the calm
    market; two inputs below the development range in ~12% of hours), integration 36/36.
  - **328 of 500 prospective hours.**
- **Audit against the intended product:** most of it already existed. The gaps were:
  - failed runs left no trace (a backup slot that filled the hour erased the evidence);
  - no explicit predicted-vs-actual;
  - no change-over-time view;
  - no unified incident history.
- **Built:**
  - `reporting_incidents` (append-only even for the owner) and `agent/reporting/incidents.py`: failed
    runs come from GitHub's `workflow_run` event, with fields passed as environment variables and
    validated strictly; the publisher records its own failures and gaps over 3 h. The 16 failed runs
    of 2026-09-21/22 were backfilled from GitHub's run history.
  - The reporting workflow now also follows the Watchdog and publishes after failures too.
  - `signal_vs_actual` per outcome (registered `SIGNAL_TO_LABEL`); E001's acted-hour comparison (equal
    to the weekly report's); `trends` per week with neutral wording; `overview`; `latest_matured_run`;
    `headline_status`; `incident_history` with what is not captured.
  - The handoff doc.
- **Rollout:**
  1. Code first (`c7b52e2`; the publisher tolerates a missing incidents table).
  2. One transaction created the table AND granted the job role its rights (19:17:10 UTC).
  3. The role file was pushed 3 s later (`5397242`).
  4. Verified: the role check is exact, the security check shows only the three tables, and integration
     passes 36/36 including the live drift check.
- **Mutation guards:** 77 in total, all 33 on this boundary caught, both controls held.
- **Nothing** in prediction, scoring, thresholds, features, the shadow model, the checkpoint code or
  rules, LIVE_EVALUATION.md, the holdout, `hourly.yml` or `watchdog.yml` changed.
- 555 unit tests.
- Paused at ~20:25 UTC mid-verification; resumed and verified 2026-10-06 (next entry).

**2026-10-06 — resumed; the stats backend's first live runs verified; last small gaps closed.**
- **Overnight (GitHub and the live database):**
  - On 2026-10-05, GitHub had no runner free from about 20:12 to 21:22 UTC:
    - the 20:12 dispatched run waited 15 min without one and was cancelled;
    - the 21:12 run waited 10 min, then succeeded;
    - GitHub fired none of its backup slots between 20:12 and 22:32.
  - So **the 2026-10-05 19:00 hour is missing**. It is permanent and never backfilled; our code never
    started.
  - Every other hour since was recorded by `bitcoin_agent`, with 0 shadow errors.
  - The heartbeat went 2 h 10 min without a ping, beyond its 1 h 30 min allowance, so healthchecks.io most
    likely sent a "down" email.
- **The new reporting code, verified live:**
  - **Its first run (20:27, after the failed run):** the incident job recorded the failure. The publish
    job got no runner either (the same outage) and was cancelled. The gap, 2 h 10 min, is under the
    3 h stale rule, so no stale incident was written (by design).
  - **Since 21:23:** 30 of 30 publishes green, with the incident job skipped after every success.
  - **The stored data matches the record:** the snapshot and all 401 run rows are byte-identical to a
    recomputation from the record at the same moment. There are 401 run rows for 401 predictions, and
    every graded 1h outcome carries `signal_vs_actual`.
  - **The incident history** shows the 16 backfilled September failures, the overnight failure (with its
    GitHub link) and the missing hour. `headline_status` stays `attention_required` until the failure is
    24 h old.
- **Gaps closed (small, reporting layer only):**
  - Below 192 hours, a signal share and the move-size running accuracy carried a Wilson band while their
    `sample` said `not_computed`. The band is now null there (a test walks the whole report; two new
    mutation guards).
  - The published capture limits now say that a publish outage under 3 h leaves no record. Nothing is
    lost, because every publish recomputes everything.
  - The handoff gained the incident item fields and kinds, a mobile-first note, and the 24-hour look-back
    of `headline_status`.
  - STATUS now states the self-check's rule correctly: it fails a run whose hour was not saved, not a past
    gap.
- **Nothing** in prediction, scoring, thresholds, features, the shadow model, the checkpoint code or
  rules, LIVE_EVALUATION.md, the holdout or any workflow changed.
- 557 unit tests; integration 36/36. Mutation guards: 79 in total, and all 34 on this boundary were caught
  (23 "stats website" + 11 reporting layer), with both controls held.
  - Correction: the 2026-10-05 entry's "33" counted one re-run guard twice. The boundary then had 32.
  **346 of 500 prospective hours.**
- **The stats backend is complete.** What remains is the Lovable frontend and the owner's steps
  (`open_user_actions.md` item 6). The main system is back in pre-500h monitoring (checkpoint ≈ 2026-10-12).

**2026-10-08 — formal audit and quality gate (the user's brief; observational): `research/AUDIT_2026-10-08.md`.**
- **The brief assumed 500+ prospective hours; the system has 400.**
  - The 500-hour first look is due ≈ 2026-10-12 23:00 UTC, and its command refuses to run early.
  - Every live figure below is descriptive, not a checkpoint. Nothing was decided or changed on it.
- **Integrity clean:**
  - parity 451/451 hours (0 breaks); shadow inputs 401 × 9 within 1e-6;
  - all 451 stored signals reproduce from their stored category scores;
  - 0 of 2,008 outcomes graded early; 0 non-prospective shadow rows; holdout sealed;
  - security, role and drift checks OK; 0 vulnerable packages.
  - 558 unit and 36 integration tests pass; mutation guards 79/79 (both controls held).
- **Direction signal: still no predictive value.**
  - 1h: matched 0.519 [0.462, 0.575] (n = 293) against a majority baseline of 0.504.
  - 24h and 72h are below baseline, on only about 18 and 5 independent windows.
  - The consistency score is unrelated to being right (Spearman −0.024).
  - News alone changed 22 of 451 signals (4.9%), mostly to HOLD.
- **Move-size model, 400 prospective hours:**
  - ahead of E019's no-fitting EWMA rule by Brier **−0.0140 [−0.0231, −0.0054]** (validation −0.0146;
    the interval is optimistic, E025);
  - calibration-in-the-large +0.034 [−0.013, +0.080];
  - ECE 0.071, which cannot be interpreted at this size (E024).
  - **All 400 hours are in the low-volatility tercile.**
- **Found and fixed (the one change):** from 2026-09-26 the weekly report's 7-day health line read
  "0 of 167", because `expected_hours` stepped from an unaligned start. Fixed in `c05ee3c` with a
  regression test; the two affected reports are left as written.
- **Found, recorded, not fixed:**
  - the 1h edge interval prints n/a (1 of 2,000 resamples has no SELL hour);
  - the experiment-JSON field names drifted from their README.
- **A second missing hour, 2026-10-07 14:00:**
  - no run started between 14:46 and 16:12 UTC;
  - `pg_cron` queued the dispatch, but GitHub's answer is gone after `pg_net`'s ~6 h retention;
  - no backup slot fired;
  - most likely **no alarm**: the heartbeat pings were 87 min apart, inside the 90 min allowance.
  - 11 of 466 hours are now missing.
- **Docs corrected:** `observability.md` (a skipped hour does not fail the next self-check),
  `INTERIM_PLAN_AUDIT.md` row A, and the STATUS snapshot.
- **Gate YELLOW:** for observability and reliability, not research validity. Candidate research
  directions are listed for the user's review, none tested. The one with a deadline is a calm-market
  expectation study, useful only before the 500-hour reading.
- **PAUSED 2026-10-08 ~20:40 UTC, on the user's instruction, after the formal audit was finished.**
  - Everything is committed and pushed: `c05ee3c` (the fix) and `2deb42f` (the audit). GitHub's tests
    are green, the tree is clean, and nothing is running.
  - **The governing prompt on resume** is the user's 2026-10-08 "formal AUDIT / STATUS / EVALUATION
    GATE" brief:
    - its 37 rules, the anti-rush rule and the one-change rule;
    - no tuning on prospective or holdout results;
    - "do not decide the next feature yet".

    Its report is `research/AUDIT_2026-10-08.md`. The next research step is the USER's decision after
    reviewing it.
  - **First thing on resume:**
    1. Re-measure, do not assume. Run `python -m agent.research.live_checkpoint` (400 of 500 at 19:54 UTC)
       and the healthcheck, and check the missing hours since 2026-10-08 19:00, the GitHub runs and
       `reporting_incidents`.
    2. Ask for, or apply if already given, the user's decision on the audit's §15 candidates. Start none
       without it.
       - **Time-sensitive:** candidate 1, the calm-stretch expectation study (development data only), is
         useful only if it is committed before the 500-hour reading (≈ 2026-10-12 23:00 UTC). It lapses
         once 500 graded hours exist.
    3. At 500 graded hours, run `python -m agent.research.live_checkpoint` exactly as registered, then the
       strict readiness audit (`research/LIVE_EVALUATION.md`, the 500-hour procedure).
    4. Recorded, not fixed (each awaits a decision; one change at a time):
       - the weekly report's 1h edge interval "n/a" (one resample had no SELL hour);
       - the experiment-JSON field drift;
       - the operational decisions: a missed-hour alarm, `pg_net` response retention, the news cost.
  - Resumed 2026-10-09 (next entry).

**2026-10-09 — resumed from the pause; session check; two recorded defects closed; waiting for the user's decision.**
- **Since the pause (2026-10-08 18:00 → 2026-10-09 10:00 UTC):**
  - 17 of 17 hours recorded, all by `bitcoin_agent`, all Binance;
  - 0 timestamp violations, 0 news or explanation errors, 17 shadow rows with 0 errors, no incidents;
  - GitHub: 29/29 hourly runs, 31/31 publishes and 2/2 test runs green;
  - the watchdog ran only twice in about 17 h (01:22 and 10:51 UTC), GitHub's known irregularity.
  - Descriptive only: 16 of the 17 overnight signals were SELL. Nothing is read into it.
  - **416 of 500 prospective hours**; the 500-hour reading is still due ≈ 2026-10-12 23:00 UTC.
- **Closed (each its own commit, tested, nothing that predicts or judges touched):**
  - `4ec90ea`: a bootstrap resample with no BUY or no SELL hour no longer erases the weekly report's edge
    interval. It is counted and left out; above 5% the interval is withheld. Identical to the old method
    when none is undefined, which is the case on today's data at every horizon (1h: [−0.062%, +0.120%]).
    - *Corrected 2026-10-11 (audit §18.1):* the defect affected **five** weekly reports, not only the 1h
      interval of 2026-10-08:
      - 2026-09-24: 1h and 6h;
      - 2026-09-25, 09-26 and 10-05: 1h, 6h and 24h;
      - 2026-10-08: 1h.

      Its cause in the four earlier reports is inferred from the code, not rerun. The 5% cut-off is a
      judgement, not a pre-registered rule.
  - `c6ad88a`: **E014 had no row in the experiment index**, and yesterday's audit wrongly said every
    experiment was indexed (corrected with a dated note).
    - The row is added, and the README documents how the record schema actually evolved.
    - `tests/test_experiment_log.py` now requires one record and one index row per experiment, with no
      numbering gaps, and every record must state what was fixed in advance and what happened.
- **Still open:**
  - the operational decisions (a missed-hour alarm, `pg_net` response retention, the news cost);
  - **the user's decision on the audit's §15 candidates**. None has been started. Candidate 1 lapses at
    the 500-hour reading.
- 561 unit tests.

**2026-10-11 — status review; the user's decisions; documentation corrections only (audit §18).**
- **State at 18:08 UTC:**
  - **470 of 500 prospective hours**; the 500-hour reading is estimated at ≈ 2026-10-12 23:10 UTC;
  - no missed hour since 2026-10-07 and no new incident;
  - 204/204 GitHub runs since 2026-10-09 green; 0 overdue outcomes.
- **The user's decisions:**
  - **The calm-market study lapses.** A properly registered study for the 2,000-hour milestone may be
    considered after the 500-hour reading and readiness audit.
  - **The 500-hour checkpoint runs at the first active session after the counter reaches 500**, exactly
    as registered, followed by the prescribed readiness audit. No separate approval is needed. It is not
    a final verdict, and there is no tuning, no threshold change, no feature and no holdout access.
  - **Operational changes wait until after that audit.** In order: the single-missed-hour alarm, then
    keeping GitHub trigger responses. News cost and value get a separate review, with no change to the
    live weights or model. One change at a time.
  - The frozen move-size model continues to the registered 2,000-hour evaluation.
- **Corrections, documentation only (`research/AUDIT_2026-10-08.md` §18):**
  - **The edge-interval defect's scope:** five reports, not one. What was rerun is kept apart from what
    was inferred from the code, and the 5% cut-off is stated to be a judgement.
  - **The holdout is sealed for evaluation, not "untouched".** E014 and E023 have never run, no holdout
    hour has been scored, and the access log does not exist. But raw holdout-period candles were
    fetched as warm-up inputs:
    - about 233 hours by the E000 backtest;
    - about 71 hours by the weekly reports' EWMA rule since 2026-09-22;
    - back to about 2026-07-26 by the checkpoint's EWMA rule;
    - and the whole period is stored in the 2026-09-19 snapshot.

    E000's record says "sealed (not touched)"; that phrase is superseded.
  - **The 500-hour reading is not blind:** 400 of its hours were reviewed in aggregate in the audit.
  - **Test counts reconciled:**
    - full unit suite: 558 on 2026-10-08, 561 since 2026-10-09 (561/561 passed again 2026-10-11);
    - the 96 tests of 2026-10-11 were a targeted subset.
- No code, model, threshold, feature, evaluation rule, stored record or dependency changed.
- **Next:** at the first session with 500 graded hours, run `python -m agent.research.live_checkpoint`,
  then the readiness audit.

**2026-10-13 — the 500-hour first look, as registered; the strict readiness audit (revision 3).**
- **Before running:** no checkpoint file present, tree clean, `main` = GitHub; 520 graded prospective
  hours. The count reached 500 late on 2026-10-12, so this was the first active session after it.
- **The reading:** `python -m agent.research.live_checkpoint` ran once (19:32:58 → 19:33:10 UTC) and wrote
  `research/monitoring/checkpoint_500h.md/.json`, committed unchanged (`ed96b2a`, with the weekly report).
  - It read exactly the first 500 graded hours, 2026-09-21 17:00 → 2026-10-12 21:00 UTC. Checked
    independently: the 9 hours of the span left out are exactly the hours with no shadow row.
  - Integrity: 500 of 500 probabilities reproduce from their stored inputs (5.6e-16).
  - Brier gain +0.089 [+0.019, +0.137]; ρ +0.324; ahead of the free EWMA rule (Brier 0.1927 vs 0.2091).
  - Accuracy 0.698 against 0.696 for "always small", so E012's +0.05 bar is missed. ECE 0.059, which E024
    expects at this size. The model stated 0.335 on average against 0.304 observed, about 0.03 too high.
  - **No verdict, by registration.** All 500 hours were in the low-volatility regime, the reading was not
    blind, and its intervals are optimistic (E025).
- **The readiness audit, revision 3 of `docs/research/readiness_gate.md` (added; history untouched):
  19 PASS, 3 PARTIAL, 0 FAIL, 0 UNKNOWN. RELEASE CANDIDATE, not FINAL.**
  - Row 8, calibration, is counted PARTIAL from now on: prospective evidence exists and does not yet
    confirm the validation result. That is a stricter count, not a new defect; the old count gives 20/2.
  - Row 18, observability, PASS → PARTIAL: a single missed hour can pass with no alarm, GitHub's trigger
    response is lost after ~6 h, and two weekly-report defects went unseen for days (both fixed).
  - Row 21: the calendar (520 of 2,000).
  - Frontend: ready for a read-only display that shows the research state truthfully.
  - Holdout: still NOT READY. Sealed for evaluation, not untouched; the E000 runner's guard bypass is
    fixed before any E014/E023 run.
- **Evidence, 2026-10-13:**
  - unit 561/561, integration 36/36 (drift check included), dependency audit 0 vulnerable of 43,
    security and role checks OK;
  - weekly report `weekly_2026-10-13`: parity 571/571, 166 of 167 hours in 7 days, AI ≈ $10.59 per
    30 days;
  - GitHub 177/177 runs since 2026-10-11 18:00; 562 of 564 hours since the trigger fix; all Binance, all
    `bitcoin_agent`; 0 of 2,605 outcomes graded early;
  - mutation guards 79/79 on 2026-10-11 (no code has changed since).
- **Docs:** STATUS and `status.json` moved to the post-500h stage (520 of 2,000; next ≈ 2026-12-14).
  `tests/test_status_docs.py` is generalised so it stays truthful after 500:
  - the mode is read from `status.json`;
  - the verdict flag is read from the registration;
  - the count source changes after the first reading;
  - every earlier reading must exist exactly when a later checkpoint is named.

  Each new assertion was broken on purpose and caught.
- **Nothing** in prediction, scoring, thresholds, features, the shadow model, the checkpoint code or
  rules, LIVE_EVALUATION.md, the holdout, any workflow, any stored record or any dependency changed.
- **Next:**
  - the user's go-ahead for the operational queue (first, the single-missed-hour alarm) and for the news
    first look;
  - the weekly audit, due ≈ 2026-10-20;
  - the 2,000-hour reading at the first session after 2,000 graded hours.

**2026-10-14 — the post-500h plan, Phases 0–6 (the user's brief): two operational changes, the news first look, the
first offline challenger, the directional assessment, the holdout routes.**
- **Phase 0 (read-only):**
  - 537 of 2,000 graded hours at 13:12 UTC; 11 missing hours in total, none since 2026-10-07; 0 shadow errors;
    0 overdue outcomes; no new incident.
  - `main` = GitHub at `c7ece54`; the 500-hour files are byte-identical to the committed ones.
  - The artefact's canonical sha256 is `7d53cd07…`, as pinned. Its numbers are identical to the first export
    (`d222bd7` changed guard metadata only).
- **1A (`afdb5ca`): the alarm for a single missed hour.**
  - The run that saves the first hour after a gap sends the heartbeat's `/fail` with the missing hours, once per
    gap. A late run is never reported, because nothing is backfilled, so an hour is missing only once a later hour
    is saved.
  - The success ping right after clears the check, so the heartbeat's silence alarm still works.
  - healthchecks.io's source was read: superseded "down" flips are still emailed.
  - Live: the 13:36 and 14:04 runs were green; the 14:04 run saved 13:00 and reported no gap. The email itself has
    not been seen yet.
- **1B (`76c7aff`, then `68dd8d3`): GitHub's dispatch answers are kept for 90 days.**
  - The `dispatch_responses` table is owner-only and redacted, written by its own `pg_cron` job at :47.
  - It was migrated live (schema stays 4) and scheduled. It kept 6 answers at once, and the 14:47 scheduled run
    kept the 14:12 answer (all 204).
  - `68dd8d3` fixed my summary, which had called an answer not yet copied "silent" (found live).
- **1C, E030: the news first look** (registered `014cdef` with four execution details fixed before any outcome;
  code `acf3782`; result `f459e7e`).
  - It was blind until it ran, on exactly the first 500 usable hours.
  - 1h ρ +0.046 [−0.052, +0.151], 6h +0.001, 24h −0.096. Every interval includes zero; no verdict.
- **Phase 3, E031: the first offline challenger** (registered `61db93d`; code `4ccf10b`; result `3a61547`).
  - Block-wise Platt calibration on identical rows. It removes E027's intraday offsets: worst block 0.057 → 0.012
    on validation, with no loss of skill or ranking.
  - It **fails E013's bucket rule** ([0.8, 0.9) +0.077, slope 0.976 → 0.928). **Not a candidate**; stopped for
    reassessment.
  - Hypothesis-generating only (validation wear).
- **Phase 4 (`281e368`), then the user's clarification that direction is a required track** (addendum and E032,
  registered `d8a3d5f`, code `d1b5dca`, result `237612c`). E011's faint 1h P(UP) is real, calibrated and positive in
  8 of 8 years (Brier skill +0.0038 / +0.0043 vs a leak-free base rate). But it is essentially one reversal feature
  (H_b fails) and economically negligible: measurable, not useful. Reported separately from move-size.
- **Phase 5 (`ae72678`):** the backtest runner can no longer read the holdout (it was E000's bypass). Every route
  is reviewed in `research/HOLDOUT_ROUTES.md` and pinned by `tests/test_holdout_routes.py`. The holdout is still
  sealed for evaluation, and the access log is absent.
- **Quality gate:** 615 unit tests, integration 39/39, security and role checks OK, mutation guards 87/87 (both controls held; full run at 68dd8d3, 77 min),
  GitHub's tests green on every push.
- **Nothing** in prediction, scoring, thresholds, features, `move_size_1h_v1`, the shadow record, the checkpoint
  code or rules, LIVE_EVALUATION.md or the holdout changed. 539 of 2,000 hours at 14:58 UTC.
- **Next:**
  - the user's review;
  - operational change 3 (the news cost/value review) on the user's go-ahead;
  - the weekly audit ≈ 2026-10-20;
  - the 2,000-hour reading ≈ 2026-12-14, pre-authorised.
- **PAUSED 2026-10-14 ~15:45 UTC, on the user's instruction**, after the post-500h plan's Phases 0–6 and E032.
  - `main` = GitHub, the tree is clean, and no background job is running.
  - Checks: 615 unit tests and integration 39/39; mutation guards 87/87; GitHub's tests green on every push.
  - Live: the 14:00 hour was saved, there is no missed hour since 2026-10-07, and the holdout is sealed (no
    access log).
  - **Governing prompt on resume:** the user's 2026-10-14 "Post-500h Research and Improvement Plan" (Phases 0–6),
    plus the user's clarification that direction is a required research track, kept separate from move-size.
  - **Waiting for the user's decisions; start none of them without one:**
    1. operational change 3, the news cost and value review;
    2. after E031, whether to register a new move-size hypothesis;
    3. after E032, whether to start a prospective direction shadow track (a frozen one-feature rule with its
       own checkpoints);
    4. whether to clip the registered checkpoint's EWMA warm-up at the holdout's end before the 2,000-hour
       reading (`research/HOLDOUT_ROUTES.md`).
  - **First thing on resume:**
    1. Re-measure, do not assume: `python -m agent.reporting health` (the count),
       `python -m agent.healthcheck --max-age-hours 2`, any missing hours since 2026-10-14 14:00 UTC,
       `python -m agent.database.dispatch_log --hours 24` (each :12 answer is copied at :47), the GitHub runs,
       and `reporting_incidents`.
    2. If an hour was missed, confirm with the user that healthchecks.io emailed the missed-hour signal. That
       is the one unobserved piece of operational change 1, and readiness row 18 waits on it.
    3. Apply the user's decisions, one change at a time.
    4. The weekly audit is due ≈ 2026-10-20. The 2,000-hour reading (≈ 2026-12-14) runs at the first session
       after 2,000 graded hours, as registered, with no separate approval.

**2026-10-14 (evening) — the user's "MASTER PLAN AFTER THE 500-HOUR EVALUATION": Phase 0 and Phase 1 (3A, 3B) so far.**
- **The master plan answered the four pending decisions:**
  - the news cost/value review: yes, read-only;
  - one new move-size hypothesis: yes, after the diagnosis, if justified;
  - a prospective direction shadow track: yes, isolated and pre-registered;
  - the EWMA warm-up must not read the holdout: yes.

  It is sequential: Phase 0 → 1 → 2 (diagnosis) → 3 (direction shadow track) → 4 (one move-size hypothesis) → 5
  (monitoring, weekly audit) → 6 (report).
- **Phase 0 (read-only, passed):**
  - `main` = GitHub at `f6b49f4`, the tree clean, no processes;
  - every live run since the pause green (8 hourly, 1 watchdog, 9 reporting, 2 tests);
  - 544 of 2,000 graded hours at 19:56 UTC, no new missing hour, 0 shadow errors, 0 overdue;
  - security and role checks OK; 615 unit tests.
  - One doc/code mismatch was corrected (`d46bb0e`: `migrate` applies five schema files, not three).
  - An old stash from September exists ("duplicate drafts … superseded by e272d40"). It predates this work and is
    left untouched.
- **3A, the warm-up and the holdout (passed):**
  - **Amendment A1** to `research/LIVE_EVALUATION.md` (protocol 1 → 1.1) was registered first (`f258fa2`), then
    the code (`48e080b`).
  - The free EWMA rule's warm-up now starts no earlier than the buffer's first hour (2026-08-20 00:00 UTC). It is
    clipped in `weekly_report.ewma_fetch_hours`, refused for invalid windows, and the returned candles are
    checked.
  - The old window reached ~2026-07-26 at 500 h and would have reached ~2026-05-23 at 2,000 h, because the live
    span was counted twice.
  - The effect is a stated bound, ≤ ~3e-10 at judged hours, tested on synthetic candles. It is not measured,
    because measuring it would mean reading the holdout.
  - The 500-hour reading stays as written.
  - Verified live: the real fetch asks only from 2026-08-20 00:00, and no holdout log exists.
  - The E000 bypass closure was re-verified from code and tests. 7 new tests; holdout mutation guards 5/5.
- **3B, the missed-hour email (PARTIAL, waiting for the user):** the manual workflow *Alert delivery test*
  (`029c2d5`, `.github/workflows/alert_test.yml`, active on GitHub) sends ONE report labelled as a test, through
  the real signal's code and curl line. The user must run it once and confirm the email. Row 18 stays PARTIAL
  until then.
- 627 unit tests; GitHub's tests are green on every push.
- **PAUSED 2026-10-14 ~20:45 UTC, on the user's instruction, after 3B was finished.**
  - `main` = GitHub at the pause commit, the tree is clean, and no background job is running.
  - **Governing prompt on resume:** the user's "MASTER PLAN AFTER THE 500-HOUR EVALUATION" (2026-10-14). Its rules
    1.1–1.6 are binding: sequential phases; v1 frozen; the holdout absolute; evidence before models; statistics
    ≠ economics; small, traceable changes.
  - **Resume at exactly this spot: master plan Phase 1, step 3C.**
    1. Re-measure first: `python -m agent.reporting health`, the healthcheck, missing hours, GitHub runs.
    2. Ask whether the user has run *Alert delivery test* and received the email. If yes, record 3B as verified
       (readiness row 18 can then be re-assessed). If not, it stays PARTIAL.
    3. **3C:** verify the dispatch-answer retention.
       - Inspect the recent rows and timestamps of `dispatch_responses` against `cron.job_run_details`.
       - Confirm owner-only access, redaction and length limits on the live table.
       - Show that a future failure cannot vanish silently. The answer is kept for 90 days, and a slot with no
         answer shows in `dispatch_log`. Consider whether the weekly audit should run the summary.
    4. **3D:** the read-only news cost/value report: costs, calls and tokens, errors, how often news changes the
       signal, the documented weighting, and what E030 can and cannot say. No production change.
    5. Quality gate 1, then Phase 2 (the diagnosis table), then Phase 3, Phase 4, and Phase 5 alongside.
  - Weekly audit due ≈ 2026-10-20. The 2,000-hour reading (≈ 2026-12-14) runs only after every integrity check
    passes.

**2026-10-15 — resumed at 3C; master plan Phase 1 finished, Phase 2 done, Phase 3 (the direction shadow track is collecting) and Phase 4 (E035, not a candidate) done.**
- **Resumed exactly at 3C** after re-measuring. The user had run *Alert delivery test*: the "down" email arrived
  (13:36:47 UTC) with the labelled text. The first hourly run after it (14:12) found no gap, its ping arrived at
  14:13:24, and the "up" email followed (36 min 37 s down). **3B verified end to end.**
- **3C (`21dd13d`):** dispatch-answer retention verified live (29/29 kept, owner-only, redaction and bounds live); the
  weekly report now shows the week's answers and flags any refused, timed-out or unanswered dispatch.
- **3D (`5cc1220`, read-only):** news costs ≈ $7.66 per 30 days (74% of the AI cost), changes 5.5% of signals (mostly
  to HOLD); its value is unknown until the registered verdict (≈ 2027-02). Nothing changed.
- **Quality gate 1 (`add581c`):** readiness revision 3 addendum 2, row 18 observability PARTIAL → PASS: **20 PASS,
  2 PARTIAL** (calibration not yet confirmed prospectively; prospective monitoring). Still a RELEASE CANDIDATE.
- **Phase 2 (`44c07d0`, analysis only):** `research/DIAGNOSIS_2026-10-15.md`, eight weak points, each with its single
  next step and its stop rule. The 500-hour over-statement is not established (+0.031 [−0.013, +0.070]; the raw model
  is level and Platt adds +0.034; slope ≈ 1, no over-confidence). E031 failed from slope noise; the intraday effect
  is a level per block. E032 reproduces exactly.
- **Phase 3, the prospective direction shadow track (E034):**
  - **E033 (planning, development only; `970a94a` registered, `d00ec1a` result):** model vs base rate needs ≈ 4,700 /
    6,400 graded hours for 80% power; model vs one feature 15,000–188,000 (undecidable). **No direction conclusion
    is possible by 2026-12-14.**
  - **Registered before any code (`e93335e`):** `research/DIRECTION_TRACK.md` v1.0. Readings at 1,000 / 3,000 eligible
    hours (no verdict) and **6,500 (the verdict)**; IMPROVEMENT / SKILL BUT MISCALIBRATED / NO IMPROVEMENT /
    INSUFFICIENT EVIDENCE; economics descriptive at 0.11% / 0.085% / 0.02% one way. **Amendment 1.1 (`6a7a938`,
    before any row): the readings are blind** — routine reports show only operational counts for this track.
  - **Frozen artefact `direction_1h_v1` (`35fa208`):** 64,156 development rows to 2025-06-29 22:00 UTC; M = E032's
    eight-input logistic, F = taker-buy share alone, B = UP share 0.5097; sha256 `f04d6e32…` pinned. The live inputs
    are the research code's own (400 development hours reproduce E032's rows to 3e-14).
  - **Storage (`e3042b6`), applied live 14:56 UTC in one transaction with the grants, pushed seconds later:**
    `shadow_direction` + `shadow_direction_errors`, immutable / append-only, CHECKs, RLS, API roles revoked;
    `bitcoin_agent` SELECT/INSERT + outcome-only UPDATE (26 policies). Role and security checks OK; `migrate` a no-op;
    integration 41/41 including the live drift check.
  - **Hourly job (`0a70d26`, pushed 15:23 UTC):** two steps after the publish step; failures recorded, exit 0.
    - **Collecting since the 15:00 UTC hour of 2026-10-15**, written 16:13 UTC by the dispatched run at `f47e7bd`: every step green (the direction step 4 s, its grading 1 s), status ok, both live cross-checks matched, the entry price kept, the artefact hash right, no errors. `python -m agent.research.direction_checkpoint` live: 1 row, pending, nothing written.
  - **Reading code (`f47e7bd`):** `python -m agent.research.direction_checkpoint`, tested on synthetic rows only;
    the weekly report gained an operational-only line for the track.
  - **Mutation guards: 16 direction guards, all 16 caught (both controls held).** One first SURVIVED ("category scores on a different
    window"): a one-candle-shorter window moves momentum by ≤ 2.6e-7, below the definition guard's cross-machine 1e-6
    tolerance; closed with an exact same-machine parity test (`e8f7da8`).
- **Nothing** in prediction, scoring, thresholds, features, `move_size_1h_v1`, its shadow record, its checkpoint code
  or rules, `LIVE_EVALUATION.md` or the holdout changed. `research/HOLDOUT_ACCESS.log` does not exist.
- **Grading verified live:** the 17:07 UTC backup slot wrote the second row (the 16:00 hour) and graded the first
  (17:07:40, after its target candle closed). Both cross-checks matched, 0 errors.
- **Phase 5, the 2,000-hour pre-check (`9e7cd41`):** `python -m agent.research.checkpoint_precheck` checks the master
  plan's eight integrity requirements without reading any outcome value. The dry run passes every mandatory item
  (565 hours, all in the calm tercile), and 4 commits since the 500-hour reading are listed for review.
  - **CI slip, fixed (`96c1148`):** two of its tests assumed full git history. GitHub's runner checks out one commit,
    so the Tests run for `9e7cd41` failed; the user forwarded the email.
  - The fix was verified in a one-commit clone (689 passed) and on GitHub. Production was never affected.
- 689 unit tests; integration 41/41 (live drift included); security and role checks OK; GitHub's tests green again
  from `96c1148`.
- **Phase 4, E035 — the master plan's one move-size hypothesis (registered `1ff9e12`, code `70ca360`, run once):
  NOT A CANDIDATE; the intraday-calibration line is CLOSED, as registered.** One shared Platt slope plus four block
  intercepts, on E031's own machinery (the incumbent reproduces E031 to the digit):
  - H_a, H_b and H_d hold: the offsets 0.057 → 0.008; validation Brier is even better, +0.00074 [+0.00011, +0.00132];
    ρ +0.360 → +0.369.
  - **H_c fails at E031's bucket:** [0.8, 0.9) is over-stated by +0.069 (n 262; E031 +0.077; the incumbent +0.028).
  - So the diagnosis's "too many degrees of freedom" was only part of the cause (an update is appended to
    `research/DIAGNOSIS_2026-10-15.md`). No further variant runs.
- **Next (Phase 5, monitoring; nothing to start):**
  - the weekly audit ≈ 2026-10-20 (weekly report, integration including drift, dependency audit, the
    direction track's operational line);
  - the direction first look at 1,000 eligible hours (≈ late November);
  - the 2,000-hour move-size reading ≈ 2026-12-14, after the integrity checklist.

**2026-10-16 — the user's "MASTER PLAN ADDENDUM — PROCESS CORRECTIONS AND MONITORING HARDENING" (items 1–8).**
It supplements the master plan; Phase 5 (monitoring) continues afterwards. No model, rule, threshold or registered
experiment changed.
- **1, state verified (read-only):**
  - `main` = GitHub at `7c15c87`; no Python process running.
  - The "stopped background command" `bkphh3vlx` was a Monitor that only waited for a scratch file and printed it.
    It was killed at expiry, touched no repository file or database, and left nothing partial.
  - Counts: 585 of 2,000 graded hours; the direction track had 21 rows, 0 errors; no missing hour since 2026-10-14;
    0 overdue outcomes; last 40 GitHub runs green. Nothing differed from the report.
- **2 (`098222b`):** CLAUDE.md's current-stage summary now says 20 PASS / 2 PARTIAL (it still said 19 / 3).
  - The 500-hour gap (stated 0.335 vs observed 0.304) is now worded everywhere active as a **descriptive** +0.031
    whose interval [−0.013, +0.070] includes zero, not an established over-statement.
  - Readiness gate addendum 3 (wording only).
- **3 (`941f099`): `tools/gate.py`, the one fail-safe way to commit and push** (`docs/ops/QUALITY_GATE.md`).
  - It stops at the first failing step, prints NOT RUN for the rest and returns the real exit code.
  - `ship` commits only after a passed gate, with exactly the tested tree. `push` checks that the push landed.
  - Proven in a throwaway clone with a fake remote: a failing test gave exit 1 with no commit and no push.
  - Every later commit today went through it, and it stopped one (item 5).
- **4 (`3aeb108`): the 2,000-hour pre-check now fails closed.**
  - Real gaps fixed: rule 3 only said REVIEW; a crash was a traceback; exit 0 meant both "ready" and "not reached";
    rule 2 ignored input definitions; rule 6 ignored the pass thresholds.
  - Every commit on the checkpoint's path since the last reading now needs an evidenced review in
    `research/CHECKPOINT_PATH_REVIEWS.json`. The four existing commits were reviewed by a function-source
    comparison: only A1 (`48e080b`) changed anything the checkpoint uses, and `live_checkpoint.py` is unchanged
    since `ed96b2a`.
  - Exit codes: 0 READY, 3 not reached, 1 FAIL.
  - 35 tests, 23 mutation guards (23/23 caught).
- **5 (`38311b4`, `03e6604`): the direction track's own alert** (`agent/direction_shadow/health.py`):
  - a separate healthchecks.io check (secret `DIRECTION_HEARTBEAT_URL`) and the protected append-only
    `shadow_direction_health` (UNIQUE per event, applied live 13:50 UTC in one transaction, pushed 13:57 after
    integration 43/43);
  - success ping when the latest hour is valid; nothing for a late but recoverable hour; one /fail per incident for
    a lost hour; recovery recorded.
  - **A mutation survived** (the UNIQUE constraint): the text test also matched a SQL comment. The gate stopped the
    push; the test now strips comments; 13/13 caught.
  - Live: the 14:12 run's new step is green; state healthy, 0 events, 0 errors.
  - **The alert is inert until the user adds the check and its secret and runs the manual *Direction alert delivery
    test*** (`open_user_actions.md` item 7). The delivery is therefore NOT yet verified.
- **6 (`1a7ad2e`): `python -m agent.research.direction_integrity`**, blind (counts only). Live: 9 of 9 PASS on 22 rows.
  - The version and artefact are as registered, and the fit used development data only.
  - The timestamps are aligned and every row is prospective.
  - The probabilities reproduce (5.0e-16).
  - 21 of 21 gradings, and every input, match the exchange's candles.
  - 0 hours skipped; no reading file.
  - **This is operational validation only.** 22 hours say nothing about predictive skill.
- **7 (`d9b14f3`): `research/COST_ASSUMPTIONS_2026-10-16.md`**, read-only; E034's grid unchanged.
  - Verified: Binance Regular User 0.100% / 0.100% (0.075% with BNB); Kraken Pro Level 1 0.40% / 0.80%.
  - Unverified: Coinbase Advanced (HTTP 403) and OKX.
  - One order-book snapshot: spread 1 tick (about 0.00001%), slippage under 0.01% up to 100,000 USDT.
- **8, final verification at `4441b6c`:**
  - **The complete mutation suite in one execution: 150 of 150 caught, both controls held, every file restored byte
    for byte.** It ran in a clean clone (121 min, exit 0). The 150 are the 104 earlier guards plus 5 quality gate,
    23 pre-check, 13 direction alert and 5 direction integrity.
    - An earlier full run, on `3aeb108`, was stopped at 66 of 132 (all caught) because this one superseded it.
  - Unit tests all passed, and integration 43/43 including the live drift check (806 tests collected).
  - Security OK (13 tables); the role is exact (28 policies); 0 vulnerable packages of 43.
  - The pre-check exits 3, as it should (587 of 2,000).
  - GitHub CI is green on all 7 pushes of the day.
  - Live: the 14:12 and 15:12 runs were green including the new direction-health step; the direction track is
    healthy, 0 errors, 0 lost hours.
  - **Still open, the user's step:** the direction check, its secret and the delivery test (item 7).

**2026-10-17 — the direction alert verified end to end; Phase 5 monitoring continues.**
- **The user's delivery test (2026-10-16):** `bitcoin_direction_track` went DOWN at 16:51:41 UTC with the labelled
  text. The hourly run started at 16:53:02 UTC (the :52 backup slot) sent the real success ping at 16:53:47 UTC, the
  second of the "up" email (GitHub's step record). Both paths are proven; no user action is open.
- **Corrected:** the test text named the main model's "Alert delivery test" workflow. It now names "Direction alert
  delivery test", and a test reads the name from the workflow file.
- **Session check, 07:06 UTC:** 603 of 2,000 graded hours; no missing hour since 2026-10-14; 0 errors on either track;
  0 overdue; no incident; the last 60 GitHub runs green; the direction track 39 rows, 0 lost hours.

**2026-10-17 (later) — the user's "MASTER PLAN: SAFE SIGNAL RESEARCH, DATA INTEGRITY, AND EVIDENCE-DRIVEN MODEL
IMPROVEMENT" (Phases 1–8), after the read-only signal inventory. Phase 1 DONE; Phase 2 (registration only) next.**
- **Phase 1, the historical data boundary** (report: `research/DATA_BOUNDARY_2026-10-17.md`).
  - **Before:** the six side loaders and `load_bars` read their whole files, holdout rows included, into memory.
    They took the newest file of a kind and downloaded one when none existed. No holdout hour was ever scored.
  - **Now:** `agent/research/snapshots.py` is the one reader, for registered files only.
    - Each file is pinned by its name, its development rows' count and sha256, and the whole file's sha256.
    - Rows are cut by visibility at 2025-07-01 00:00 UTC, and reading stops at the first row past it.
    - Rows past it are served only after `load_bars(allow_holdout=True, reason=...)` opened the holdout.
    - Nothing is downloaded.
  - **Commits:** `ec4db68` (side data) and `59aa794` (`load_bars`, which the plan had not listed; the user agreed).
  - **Checks:**
    - unit tests 788 passed, integration 43/43 twice;
    - mutation guards: 9/9, then 11/11 on area *data-boundary* (161 in total);
    - security and role checks OK; CI green on every push.
- **Found by the scan: the macro snapshot is not daily.** It holds quarterly or monthly bars, stamped at their start
  and holding their end-of-period close, so values were used up to ~3 months early.
  - E006 is VOID and E011's set B is void; the dollar/yield watch item is withdrawn.
  - Dated corrections were added and nothing was rewritten (`beb6c6b`). The weekly report's watch line changed, with
    a written review in `research/CHECKPOINT_PATH_REVIEWS.json`; the functions the reading uses are unchanged.
  - The snapshot is refused. The user's decision: no new macro snapshot now.
- **The pre-check:** exit 3 (606 of 2,000), every mandatory item PASS. Nothing in prediction, scoring, the frozen
  models, the live paths, the checkpoints or the holdout changed; `research/HOLDOUT_ACCESS.log` does not exist.
- **Phase 2 DONE (registration only, nothing run):** E036 (MS-A, move-size) and E037 (D1 and D2, direction) are
  registered in `research/experiments/` before any code for them.
  - Each fixes the inputs, data fingerprints, walk-forward, identical rows and baselines (E019's EWMA rule for
    move-size; F and B for direction).
  - Each fixes the paired 48 h bootstrap (2,000 resamples, seed 31), with Holm over D1/D2.
  - Each fixes the 1.10× practical bar, the calibration rules and the 6-of-8 year rule.
  - Each fixes SUPPORTED / NOT_SUPPORTED / INCONCLUSIVE, the tripwires and the stop rules.
- **Phase 3 DONE, gate PASSED (the user's go-ahead, 2026-10-17).** `python -m agent.research.signal_batch reproduce`
  (code `37ccab3`, 42 s) ran on the governed readers. Both references reproduced bit for bit; the largest difference
  is 0.0.
  - E018's full model and E019's EWMA rule: 51 values compared.
  - E032, re-run by its own code: 153 values compared.
  - Results are in `research/results/E036/` and `E037/`. No candidate was named, fitted or scored.
- **Phase 4 DONE (the user's go-ahead).** Code `909e00a`, committed before the run; one run, 2.3 min; development data
  only; identical rows.
  - **E036, MS-A: NOT_SUPPORTED.** The liquidity pair is slightly worse on validation: d −0.000240 [−0.000424,
    −0.000068], against a +0.0025 bar. The line is closed.
  - **E037, D1: INCONCLUSIVE.** The category scores give +0.000475 on exploration but +0.000113 [−0.000169, +0.000401]
    on validation.
  - **E037, D2: NOT_SUPPORTED, by the calibration rule.** `up_streak_6` gives +0.00158 on exploration but −0.000155
    on validation, and makes the model over-confident there (slope 0.65). The line is closed.
  - Holm-adjusted p is 0.918 for D1 and D2. Nothing adopted; nothing live, frozen or registered changed.
- **Phases 6 and 7 DONE: the batch is CLOSED** (`research/SAFE_SIGNAL_RESEARCH_REPORT_2026-10-17.md`).
  - **Consistency check:** read-only, 37 checks covering Git order, the registrations, code vs records, saved results
    vs docs, the reproductions and the data path. 0 failures, and no material problem.
  - **One wording correction:** 29 of the 36 earlier experiments examined the development years, not "about 35";
    31 with this batch.
  - **Decision:**
    - no further work on MS-A, D1 or D2, and no substitutes;
    - no change to the live model or to either frozen model;
    - no new model, shadow track or data source;
    - E006 and E011's set B are not to be used as evidence;
    - the holdout stays sealed for evaluation, which is not "untouched".
  - **What continues unchanged** (verified 2026-10-17):
    - the weekly audit, due ≈ 2026-10-20;
    - the 2,000-hour move-size reading (612 of 2,000; ≈ 2026-12-14/15) and the 5,000-hour reading (≈ 2027-04-21);
    - the direction readings: 47 eligible hours now; ≈ 2026-11-26, 2027-02-17 and 2027-07-13;
    - the news verdict: about 649 of 3,140 usable hours; ≈ 2027-02-03.

**2026-10-17 (evening) — the Anthropic API key rotated; an alarm for failed AI calls (the user's approval; only that).**
- **The audit** (read-only, no secret value read):
  - the one runtime consumer is the hourly job, through the repository Actions secret `ANTHROPIC_API_KEY`;
  - there are no organization or environment secrets, and Supabase Vault holds only `github_dispatch_token`;
  - the local `.env` is optional, for local runs only.
- **The rotation:** the user created a new key and updated the secret at about 18:19 UTC. The natural runs at 19:12
  and 20:12 UTC wrote the 18:00 and 19:00 hours with both AI calls working: models, token counts, no errors. The old
  key may be deleted after the user's Console check (the new key in use; the old key's last use before 18:19 UTC).
- **The audit's finding:** a failed AI call never fails the job, so an expired key would have hidden behind a green
  heartbeat.
- **The fix:**
  - The step *Heartbeat AI-failure signal* runs `python -m agent.healthcheck --ai-failure-body-file`. It sends the
    heartbeat `/fail` with the error types (and a key hint) when the newest saved hour's news step or explanation
    failed.
  - It also sets `AI_FAILING`, which holds back the success ping. The check stays down until an hour is saved with
    working AI calls: one "down" email per incident.
- **Checks:** `tests/test_ai_failure_signal.py`; mutation guards 166 (5 new, area *ai-alarm*). STATUS,
  `status.json`, `observability.md` and CHANGELOG are updated.
- **Not seen live yet:** the failing case. The clean case runs every hour.

**2026-10-20 — the weekly audit (the user's "WEEKLY AUDIT — 20 OCTOBER 2026" brief; observational, no change).**
- **Due and not a duplicate:** the last one was 2026-10-13. Period 2026-10-13 19:38 → 2026-10-20 13:16 UTC; the
  report's cutoff is 12:59:10 UTC (`research/monitoring/weekly_2026-10-20.md/.json`).
- **Operational:**
  - 167 of 167 hours in 7 days; 161 hours saved in the period, no duplicates, all by `bitcoin_agent`, all Binance;
    0 overdue outcomes; no new incident or missing hour (11 in total, the newest 2026-10-07).
  - GitHub, 751 runs in the period: hourly 317/317, reporting 345/345, watchdog 28/28, alert tests 2/2, Tests 58/59.
    The one failure is the known 2026-10-15 CI slip (run 38771258140 at `9e7cd41`, fixed by `96c1148`).
  - Dispatch answers 149/149 accepted (204; kept since 2026-10-14 08:12).
  - AI: 66 hours since the key rotation, 0 news or explanation errors. On 8 sampled runs at `663efc7` the AI-failure
    step succeeded and the success ping ran, which it cannot do with `AI_FAILING` set. The failing path is still
    unseen live. Cost ≈ $0.0143 a run ≈ $10.29 per 30 days (list-price estimate; last week $10.59).
  - Database 34 MB.
  - *Clarified 2026-10-20 (post-audit plan, Phase 2B): the counts above use different windows, and none is wrong.*
    - "167 of 167" is the report's 7-day line: expected hours 2026-10-13 13:00 → 2026-10-20 11:00.
    - "161 hours" are the hours saved between the two reports: `as_of` 2026-10-13 19:00 → 2026-10-20 11:00,
      counted at about 13:08 UTC. The 12:00 hour was saved at 13:13, inside the stated period, so the period held
      162 by its end.
    - The GitHub run counts were also taken at about 13:07 UTC.
    - The reporting layer's `last_7d.runs` (166 at 13:04) counts saved hours with `as_of` at or after `at` − 7 days.
    - All of them have 0 missing hours. Definitions: `docs/api/reporting_v1.md` §H.
- **Integrity:**
  - parity 732/732 and shadow inputs 682 × 9 (max 2.2e-14);
  - the 2,000-hour pre-check exit 3, every mandatory item PASS;
  - direction integrity 9/9, counts only (blind);
  - the six registered snapshots' development rows verified through `snapshots.py`, macro refused;
  - no change since `72f948a` to the research records, results, `snapshots.py` or `history.py`; the 500-hour files
    are unchanged; `research/HOLDOUT_ACCESS.log` is absent.
- **Checks:** unit 807 passed (43 skipped), integration 43/43 including the drift check, 0 vulnerable packages of
  43, security and role checks OK. No secret-shaped string in tracked files except test placeholders (names
  only, no value printed).
- **Finding (MEDIUM, mine):** the registered gate `check --integration --all-mutations` FAILED at the mutation step.
  - The guard "the sealed holdout is no longer truncated" (`tools/guard_mutations.py`, from `593f31a`) no longer
    matches `agent/research/history.py`, because `59aa794` rewrote `load_bars`.
  - My own gate runs since then used `--only` subsets, which check only the selected anchors, and no test checks
    that every anchor applies.
  - The protection is still guarded by the data-boundary guard "load_bars no longer cuts a request at the holdout's
    start".
  - **Not fixed: a code change awaits the user's approval.**
- **Docs:** STATUS and `status.json` snapshot at 682 of 2,000 (13:16 UTC); the GitHub 60-day date is now
  ≈ 2026-12-19.
- **Dates at one graded hour per hour:**
  - 2,000 h ≈ 2026-12-14 and 5,000 h ≈ 2027-04-18 (≈ 04-20 at the all-time loss rate);
  - direction 1,000 / 3,000 / 6,500 ≈ 2026-11-26 / 2027-02-17 / 2027-07-13;
  - news verdict ≈ 2027-01-29 (≈ 02-03 at the all-time usable rate).

**2026-10-20 (later) — the user's "POST-AUDIT IMPROVEMENT PLAN" (Phases 1–6): F1 repaired, monitoring and counts
reviewed, an evidence assessment; back to monitoring.** Test tooling and documentation only. Nothing under `agent/`,
`research/` (except the new assessment), `.github/`, the data, the models, the checkpoints or the holdout changed.
- **Phase 1:**
  - `f05606b` re-points the stale guard to `load_bars`' current truncation condition. Its description is corrected:
    the governed reader would refuse the request, not read it silently. It is caught by
    `test_loader_truncates_at_the_holdout_by_default`.
  - `368df96`: `stale_anchors()` plus `tests/test_guard_anchors.py` check, on every commit, that every guard finds
    its target. The check is proven to fail on a deliberately broken real anchor. Mutation runs leave that one
    test out (control 2 proves it).
  - **The complete suite in a disposable clone at `368df96`: 166 registered, 166 executed, 166 caught; 0 survived,
    skipped or invalid; both controls held; 135.6 min.**
    - One guard (#3, the true-range shift) was caught by a collection error. That error is the frozen direction
      artefact's own definition check (`ModelVersionError`): genuine.
    - Afterwards the repository was unchanged, the 7 data files' metadata identical, and the holdout log absent.
- **Phase 2 (docs only):**
  - `f94417e`: the count definitions. 167 / 161 / 166 are different windows. `reporting_v1.md` §H now says that
    `runs` means saved hours, and that "hours without a shadow row" excludes hours with no prediction (9 = 7 + 2,
    checked).
  - `95052ad`: the alarm paths' fail-safety in `observability.md`. The one material blind spot is the external
    healthchecks.io chain itself. A one-minute dashboard look per weekly audit is **proposed, not adopted**.
  - `d6531d7`: the Anthropic key renewal procedure (`open_user_actions.md` item 8). **The new key's expiry date is
    asked of the user**, not guessed.
  - Cost records suffice for weekly review. Spend is bounded by design at about $0.10 per saved hour (token
    limits) against about $0.014 typical.
- **Phase 3 (read-only):**
  - the pre-check exits 3 with every mandatory item PASS, and none of today's commits is on the checkpoint path;
  - direction integrity 9/9 on 121 rows (counts only);
  - security and role checks OK; the snapshots verified;
  - no research record, result or registration changed.
- **Phase 4:** `research/EVIDENCE_ASSESSMENT_2026-10-20.md` covers six areas, each with registered criteria and
  statuses, and no score. New in it:
  - **no backup or restore procedure exists for the database**, which holds the only copy of the prospective
    record;
  - six proposals for later pre-registration (P1–P6), none adopted.
- **Back to monitoring:** weekly audit ≈ 2026-10-27; direction first look ≈ 2026-11-26; 2,000 h ≈ 2026-12-14.

**2026-10-20 (evening) → 2026-10-21 — the user's "Protect live evidence and prepare direction-first research" plan,
then its revision ("skip backup setup and proceed").**
- **Backup:**
  - **The tool** (`1820d8a`): encrypted, read-only snapshot backups, `agent/database/backup.py`. Tests: 18 unit, 4
    integration on synthetic scratch schemas. 7 guards, all caught; mutation guards now 173. CI green.
  - **The user's decisions:** a GPG key pair the user holds; this PC plus OneDrive; the existing maintenance connection.
  - **Then paused:** the user's GPG key setup failed (`keyboxd` error), and **the user paused the backup work**
    (2026-10-21). This is an explicit change of scope: no alternative method, and no GPG command.
  - **`faeed70`:**
    - the tool and `docs/ops/BACKUP.md` are marked PAUSED and inactive, never run on real data;
    - the GPG round-trip tests are opt-in (`BITCOIN_AGENT_BACKUP_TESTS=1`), so the weekly integration suite runs
      no GPG command;
    - **"no verified backup exists" is recorded as an unresolved operational risk** in STATUS and `status.json`.
- **Housekeeping (`faeed70`):**
  - the Anthropic key expires **2027-01-31**, with a reminder on **2027-01-17** in the calendar, which the weekly audit
    now reads for items due within four weeks;
  - the user's healthchecks.io look of 2026-10-20 is recorded, without being claimed as proof of delivery.
- **Direction-first review** (`research/DIRECTION_RESEARCH_REVIEW_2026-10-21.md`, read-only; no experiment, fit or
  registration; the blind track and the holdout not read):
  - **Architecture:** BUY/HOLD/SELL is a hand-set five-category score (±0.15) with no horizon, probability or cost. Its
    momentum enters as continuation, while the measured 1h structure is reversal. The frozen direction model learned
    negative momentum and taker-buy coefficients.
  - **External evidence:** nine sources, with their levels and what could be verified. Hourly direction is weakly
    efficient. The positive results are daily, cross-sectional, tick-level or futures-based. A 2026 preprint finds
    the same reversal after taker flow, below costs.
  - **Ranked roadmap:**
    1. wait for the registered readings;
    2. a decision-layer redesign, on paper and registered, after the 2,000-hour reading;
    3. the funding re-test, as registered (≈ 2027-03);
    4. prospective collection of new order-flow data, if the user decides;
    5. a daily target, deferred;
    6. recalibration, only if the verdict asks for it.
  - **Rejected:** complex models now, another broad offline search (the development data is too worn), re-running
    closed lines, and copying published models.
- **Nothing** in prediction, scoring, the frozen models, the direction track, the news evaluation, the checkpoints, the
  schema, the roles or the workflows changed.

**2026-10-21 (evening) — the reporting tables narrowed to the Bitcoin AI Control Center's one account, two-factor
only (the user's approval, after a read-only audit and the exact SQL).**
- **The change, through `python -m agent.migrate`:** on `reporting_snapshot`, `reporting_runs` and
  `reporting_incidents`, the read policy `stats_viewer_read` (any account with `app_metadata.reporting_viewer`) is
  replaced by `control_center_read`:

  ```sql
  FOR SELECT TO authenticated
  USING (auth.uid() = '9e021560-dd06-40f1-80ad-d58d44d9a3f6'::uuid AND (auth.jwt() ->> 'aal') = 'aal2')
  ```

  - That id is the dedicated dashboard account, created by the user 2026-10-21. Its TOTP factor is verified, and a
    real session reached aal2.
  - The grant is unchanged. The writer role's policies and grants are unchanged.
  - No account was created, changed or deleted. The old viewer account keeps its now-meaningless flag.
- **Rollout, as approved:**
  1. pre-checks: unit and integration tests with the drift check, the security and role checks, and a baseline
     probe in which the old account read and the new one got 0 rows;
  2. `b0f4015`: the security check learns the new rule and accepts the old one alone, so the watchdog never
     mismatched;
  3. `3c53c55`: the new rule and the strict check, committed locally;
  4. `migrate` live (≈ 16:59 UTC), then pushed through the gate with integration (drift passes) and the policy
     guards.
- **The security check now also refuses:**
  - a second API-reaching policy on these tables, because PostgreSQL ORs permissive policies (even an exact copy is
    refused);
  - any role beyond anon, authenticated and service_role that the API's `authenticator` could switch into.
  - An absent policy passes as closed, so the emergency deny-all raises no alarm.
- **The live authorization probe** (approved; read-only; rolled back; claims set inside the transaction, no
  sign-in, no token; counts only):
  - the account at aal2 reads 1 / 764 / 17 rows;
  - the account at aal1, the old viewer (with its flag, at aal1 and aal2) and another account get 0;
  - anonymous is denied;
  - every protected table is denied to the reader;
  - no website role holds any write privilege.
- **The live rules equal the repository:** the condition stored in Postgres equals the security check's and
  `schema.sql`'s, and the drift check passed after the migration.
- **Afterwards:**
  - the 17:12 UTC hourly run (`b0f4015`) saved the 16:00 hour as `bitcoin_agent` with both shadow rows and 0 errors;
  - the Reporting snapshot workflow (`3c53c55`) published at 17:14;
  - CI green on both commits.
- **Still separate, needing approval:** connecting the dashboard (URL + publishable key only, never Lovable's own
  Supabase integration), and the real browser test (password → 0 rows; authenticator code → data). The emergency
  deny-all SQL and revocation are in `docs/api/stats_access.md` §2.

**2026-10-22 — the dashboard data contract preserved in the repository (documentation only, the user's approval).**
- **What:** `docs/api/dashboard/` holds:
  - contract v1 (kept verbatim; two marked notes);
  - Supplement S1;
  - `dashboard_contract_v1.ts`, generated from one schema;
  - `dashboard_fixtures_v1.json`, fictional, produced by running the real reporting code on invented 2030 records;
  - `dashboard_reporting_client.js`, **UNTESTED reference material**;
  - a README and, in a second commit, the Lovable handoff manifest.
- **Checks (read-only):**
  - the live `reporting_snapshot` (0 errors), all 787 run rows and all 17 incident rows validate against the schema,
    with unknown keys counted as errors;
  - all fixtures validate;
  - a security scan found no secret, account id, email or protected research data.
- **Not done:** the TypeScript was not compiled and the JavaScript never run (no tools here); browser behaviour is
  untested; the generator script is not in the repository.
- **Nothing** in code, the schema, policies, workflows, models or research tracks changed. The dashboard is still not
  connected.

**2026-10-28 — the weekly audit (the user's brief; observational), then its follow-up (the user's approval: certifi
locally, the audit record).**
- **Period:** 2026-10-20 13:16 → 2026-10-28 13:54 UTC.
- **The report:** `research/monitoring/weekly_2026-10-28.md`, cutoff 13:53 UTC. The registered command wrote it with
  `--out` to a scratch folder, and it is committed unchanged.
- **Operations:**
  - 193 of 193 hours saved (reference hours 10-20 12:00 → 10-28 12:00), all by `bitcoin_agent`, all Binance, all
    0.2.0/0.2.0;
  - 0 duplicates in any table; 0 overdue outcomes; 0 errors on any track; 0 incidents.
  - GitHub: hourly 363/363 (192 dispatched + 171 backup slots), reporting 396/396, watchdog 34/34, Tests 16/16;
    dispatch answers 192/192 accepted.
- **Integrity:**
  - parity 925/925; stored probabilities reproduce (874 rows, 6.1e-16); shadow inputs within 2.2e-14;
  - direction integrity 9/9 (310 rows, counts only);
  - the six registered snapshots verified;
  - the pre-check exits 3, with every mandatory item PASS.
- **Security:**
  - security and role checks OK;
  - integration 46 passed, 4 skipped (the paused backup tests), with the drift check; the schema list is identical
    before and after;
  - secret scan: test placeholders only;
  - **the complete mutation suite caught 176 of 176** (both controls held) in a disposable clone, 2 h 43 min. The data
    files' checksums were unchanged, and the clone was deleted.
- **certifi (FAILED in the local environment, fixed locally):**
  - The finding: `certifi==2026.7.22`, advisory GHSA-6q48-6c7w-9gw2 / PYSEC-2026-4320.
    - It is rated **CRITICAL by GitHub's advisory database** (CVSS 4.0 AV:N/AC:H/AT:P/PR:N/UI:N/VC:H/VI:H).
    - It was published 2026-10-20 19:35 UTC, after the previous audit.
    - That is the advisory's severity, not the measured exposure. Locally, only maintenance HTTPS calls use the bundle;
      the database connection does not. The audit report's "MEDIUM-LOW" was my exposure estimate, and both are now
      stated separately.
  - The local fix: the `.venv` now has `certifi==2026.10.23`, and only that package changed. `pip check` is clean, and
    the audit now finds 0 of 43.
  - **Production is UNVERIFIED.** `certifi` is a transitive dependency, resolved fresh on every run, and the logs that
    would show the version need a signed-in account (the API answered HTTP 403).
  - No repository dependency change was made, because production is not confirmed affected. The user's check is
    recorded in `status.json`.
- **The 3 "unchecked" move-size rows (2026-10-04 06:00, 10-16 16:00, 10-24 00:00):**
  - A delayed backup slot wrote each shadow row 1.7–5.2 s after the candle closed, before the live prediction existed.
    So the write-time cross-check could not run, and `live_close_match` stays NULL.
  - A later read-only comparison, done twice, found all 3 reference closes equal to the live predictions' (difference
    0.0). The records are unchanged.
- **Holdout:**
  - No holdout value was read, parsed or evaluated during this audit, and the holdout was not opened. There is no
    access log, and the governed reader stopped at the development cutoff.
  - For the mutation run, the data files (which also hold the holdout period's rows) were copied byte for byte and
    checksummed; nothing was parsed past the cutoff, and the copy was deleted.
  - Historically the holdout is sealed for evaluation, not untouched (audit 2026-10-08 §18.2).
- **Counts reconciled, all at the cutoff:**
  - 929 saved hours of 940 expected since go-live (11 missing, none since 2026-10-07).
  - 925 of them are pipeline 0.2.0; the 4 earliest are 0.1.0. That gives parity's 925 checked plus 4 skipped.
  - 1h graded: 924 = 925 minus the pending 12:00 hour.
  - "927 of 927 due" counts all 929 rows, and an outcome is due 1 h after its target candle closes. So 11:00 (graded,
    inside the grace) and 12:00 (pending) are not yet due.
  - The paper record's 939 = every hour from go-live to 11:00, computed from candles, missing hours included. Its
    tracker comparison's 928 = saved rows with a graded 1h outcome.
  - Move-size: 875 rows of 884 expected since 2026-09-21 17:00 (7 lost in the incident, 2 with no prediction); 874
    graded + 1 pending.
  - Direction: 310 rows for 310 hours; 309 eligible graded + 1 pending.
  - News: 907 usable = 925 minus the 18 hours without a usable news score.
- **Freshness (17:03 UTC):**
  - the newest saved hour is 15:00 (saved 16:13 by `bitcoin_agent`);
  - +3 rows on every track since the cutoff; 0 missing, 0 duplicates, 0 errors;
  - 6/6 hourly and 6/6 reporting runs green.
- **Regime:** all 874 graded move-size hours were calm (the low tercile), so the 2,000-hour E012 verdict will most
  likely describe calm markets only. That is already documented (`research/DIAGNOSIS_2026-10-15.md` row 2); no rule
  changed.
- **Open:**
  - email delivery is unverified since the labelled tests of 2026-10-15/16 (no failure occurred);
  - **no database backup** (re-confirmed).
- **Repository:** public. This commit moves GitHub's inactivity date to ≈ 2026-12-27.
- **Next:** the weekly audit ≈ 2026-11-04; the direction first look ≈ 2026-11-26; the 2,000-hour reading ≈ 2026-12-14.
- **Nothing** in prediction, scoring, the models, the direction track, the checkpoints or their registrations, the
  schema, roles, policies or workflows changed.

**2026-11-04 — the weekly audit, Week 45 (the user's brief; read-only by default).**
- **Period:** 2026-10-28 13:54 → 2026-11-04 14:07 UTC.
- **The report:** `research/monitoring/weekly_2026-11-04.md`, cutoff 14:07 UTC. The registered command wrote it to a
  scratch folder, and it is committed unchanged. Its section 3b (the paper record) says "Could not compute", because
  the audit's hook refused the model fit's open of `data/`.
- **Operations:**
  - 168 of 168 hours saved (reference hours 10-28 13:00 → 11-04 12:00), all by `bitcoin_agent`, all Binance, all
    0.2.0/0.2.0;
  - 0 duplicates in any table; 0 overdue outcomes; 0 errors on any track; 0 incidents.
  - GitHub: hourly 281/281 (168 dispatched + 113 backup slots), reporting 304/304, watchdog 23/23, Tests 1/1.
  - Dispatch answers: 167 of 168 accepted. One timed out at `pg_net`'s limit (2026-10-30 08:12 UTC); GitHub still
    started that run, and the hour was saved.
- **Integrity:**
  - parity 1,093 of 1,093; shadow inputs 1,043 × 9 within 2.2e-14; stored probabilities reproduce (1,045 rows, 6.1e-16);
  - direction integrity 9/9 (481 rows, counts only);
  - the pre-check exits 3, with every mandatory item PASS.
  - **A fourth "unchecked" move-size row** (2026-10-30 13:00): a backup slot wrote it 3.8 s after the candle closed,
    before the live prediction existed. All 4 reference closes equal the live predictions' (difference 0.0).
- **Security:**
  - security and role checks OK; secret scan: test placeholders only;
  - **the complete mutation suite caught 176 of 176** (both controls held) in a disposable clone with no `data/`
    folder, 2 h 26 min; unit tests there 840 passed, 51 skipped. The clone was deleted.
- **Production dependencies, the first full record** (`status.json` → `production_dependencies`):
  - the user pasted the newest run's log (41835921390): 40 packages, `certifi` 2026.10.23;
  - OSV.dev lists none of those versions as vulnerable; the local audit found 0 of 43;
  - from last week's list (also the user's paste): `anyio` 4.15.1 → 4.16.0, `python-dateutil` 3.0.0 → 4.0.0, `six`
    removed; 38 unchanged. Nothing pinned;
  - 11 versions differ from the local `.venv`, so a local audit does not stand in for production;
  - the runner image and Python patch version are NOT VERIFIED.
- **Not run, under the brief (both await the user's decision):**
  - the integration suite and drift check, because they write a scratch schema and throwaway roles to the production
    database. A read-only comparison of names stood in (it agrees, and it does not compare types, defaults or
    conditions);
  - the paper record, the registered-snapshot verification and the real-snapshot unit test, because they open files
    under `data/`, which also hold the holdout period's rows.
- **My slip, disclosed to the user:** while testing whether a session setting would make the connection read-only, I
  ran `CREATE TEMP TABLE` on the production database, expecting a refusal. It executed and was rolled back, and no such
  relation remains. The setting is not honoured through the pooler. My later scripts use a read-only transaction.
- **Holdout:** no holdout value was read, parsed or evaluated, and the holdout was not opened (no access log). The
  audit's commands ran under a hook that refuses any open under `data/`, and both clones had no such folder.
  Historically the holdout is sealed for evaluation, not untouched (audit 2026-10-08 §18.2).
- **Counts reconciled, at the cutoff:**
  - 1,097 saved of 1,108 expected since go-live (11 missing, none since 2026-10-07);
  - 1,093 of them are pipeline 0.2.0 and 4 are 0.1.0, which gives parity's 1,093 compared and 4 skipped;
  - 1h graded: 1,096 = 1,097 minus the pending newest hour;
  - move-size: 1,043 rows of 1,052 expected since 2026-09-21 17:00 (7 lost in the incident, 2 with no prediction); 1,042
    graded + 1 pending;
  - direction: 478 rows, 477 eligible graded + 1 pending. The report's "479 expected" counts the 13:00 hour, whose run
    was due at 14:12, after the cutoff;
  - news: 1,075 usable = 1,093 minus the 18 hours without a usable news score.
- **Freshness (16:38 UTC):** the newest saved hour is 15:00; +3 rows on every track since the cutoff; 0 missing, 0
  duplicates, 0 errors, 0 new incidents.
- **Regime:** all 1,042 graded move-size hours were calm (the low tercile). The highest `rv_168` in the record is 95%
  of the frozen low/mid cut. The 2,000-hour E012 verdict will most likely describe calm markets only (already documented,
  `research/DIAGNOSIS_2026-10-15.md` row 2); no rule changed.
- **Open:**
  - email delivery is unverified since the labelled tests of 2026-10-15/16 (no failure occurred);
  - **no database backup** (re-confirmed).
- **Repository:** public. This commit moves GitHub's inactivity date to ≈ 2027-01-03.
- **Next:** the weekly audit ≈ 2026-11-11; the direction first look ≈ 2026-11-26; the 2,000-hour reading ≈ 2026-12-14.
- **Nothing** in prediction, scoring, the models, the direction track, the checkpoints or their registrations, the
  schema, roles, policies, workflows or dependencies changed.

**2026-11-13 — the weekly audit, Week 46 (the user's brief, dated 11 November and run on 13 November; read-only).**
- **Period:** 2026-11-04 14:07 → 2026-11-13 13:45 UTC. **Primary cutoff:** 13:44:58 UTC, the registered report's own time
  (`research/monitoring/weekly_2026-11-13.md`, committed unchanged). Every principal count uses only rows written by it.
- **How it ran:**
  - every command ran from a fresh clone with no `data/` folder, under a wrapper that made each database connection
    read-only before its first statement (the server confirmed each one) and refused any access under `data/`;
  - only `DATABASE_URL` was taken from the local `.env`, and no value was printed;
  - the guard's self-test tried one `data/` listing, which was refused before the system call.
- **Operations:**
  - 216 of 216 hours saved (reference hours 11-04 13:00 → 11-13 12:00), all by `bitcoin_agent`, all Binance, 250 candles
    and no gap each, completeness 1.000;
  - 0 duplicates; 0 overdue outcomes; 0 errors on any track; 0 new incidents.
  - GitHub: hourly 347/347 (216 dispatched, one in every clock hour, + 131 backup slots, 15.2% of 860), watchdog 27/27
    (median gap 8.4 h, longest 12.9 h), Tests 1/1, dispatch answers 216/216 accepted.
  - **Reporting 373 of 374:** run 42672133634 (2026-11-09 18:13 UTC) failed before any job started. GitHub's annotation
    is "Internal server error". The next reporting run (18:52) published, and no incident was due (no gap over 3 h).
- **Integrity:**
  - parity 1,309 of 1,309; move-size inputs 1,259 × 9 within 2.8e-14; stored probabilities 1,258 rows within 6.1e-16;
    tracker vs candles 1,312 of 1,312;
  - direction integrity 9/9 (694 rows, counts only);
  - the pre-check exits 3, with every mandatory item PASS;
  - still 4 rows without a write-time close check, none new; all 4 match exactly.
- **Structure:** the live `public` fingerprint (the integration suite's own catalog reader: types, defaults, constraint
  and index definitions, triggers, RLS, policies with conditions, API grants) equals the 2026-11-04 one. That shows no
  change since then, not agreement with the repository; the drift check did not run.
- **The 2026-11-04 probe, followed up from the session transcript and read-only catalog views:**
  - the statement was `CREATE TEMP TABLE audit_probe_never (x int)`, run once as the owner role through the local
    connection, in an ordinary (not autocommit) transaction, followed by an explicit rollback with no error;
  - `pg_stat_statements` shows it once (calls 1, rows 0);
  - no relation named `audit_probe*` exists in any schema, and a temporary table cannot outlive its session;
  - the fingerprint taken after it is unchanged.
  - Not verifiable: the rollback itself (no database log covers that day any more), and the structure between the
    2026-10-28 drift check and that fingerprint.
- **Dependencies:**
  - local audit 0 of 43; OSV.dev re-check of the 2026-11-04 production list 0 of 40;
  - **this week's production list, runner image and Python version: NOT VERIFIED** (the logs need sign-in; none pasted).
- **Tests:** unit 840 passed, 51 skipped in the clone. The full mutation suite was not run, because `QUALITY_GATE.md`
  and STATUS disagree on its cadence and no code has changed since the last two full runs (176 of 176 each).
- **Regime:** the first 16 move-size hours outside the calm tercile (mid; 2026-11-05, 11-10, 11-11). 1,243 of 1,259 are
  still calm.
- **Running move-size figures (descriptive, n = 1,258, intervals optimistic):** Brier skill +9.8% [+5.4, +14.1]; ρ
  +0.332; ECE 0.030; ahead of the EWMA rule (0.2004 vs 0.2195); accuracy 0.682 vs 0.667 naive, +1.5 points against the
  registered +5.
- **Holdout:** not opened; no holdout value read; no access log. Sealed for evaluation, not historically untouched.
- **Counts at the cutoff:** 1,313 saved of 1,324 expected since go-live (11 missing, none since 2026-10-07); 1,309 at
  pipeline 0.2.0 and 4 at 0.1.0; 1h graded 1,312; move-size 1,259 rows of 1,268 expected (9 without a row), 1,258 graded
  + 1 pending; direction 694 rows, 693 eligible + 1 pending; news 1,291 usable.
- **Open:** email delivery unverified since 2026-10-15/16; **no database backup** (re-confirmed).
- **Repository:** this commit moves GitHub's inactivity date to ≈ 2027-01-12.
- **Next:** the weekly audit ≈ 2026-11-18; the direction first look ≈ 2026-11-26; the 2,000-hour reading ≈ 2026-12-14.
- **Nothing** in prediction, scoring, the models, the direction track, the checkpoints or their registrations, the
  schema, roles, policies, workflows or dependencies changed.

**2026-11-14 — the trading platform begins (the owner's brief: a website/PWA with real-money automatic trading).**
- **The owner's decisions:** principle 10 replaced (real-money automatic trading through the separate, capped execution
  layer); venue **Firi**; go live after tests, with a minimum-size first order the owner watches. The owner added:
  "this is not paper trading", and the weekly audits continue.
- **Evidence given before the decisions** (`docs/platform/PLATFORM_PLAN.md` section 2):
  - the owner's rule on the live record since go-live: −12.3% at 0.10% fees, against −18.9% for buy-and-hold and 0%
    for cash; its timing was no better than chance (descriptive, nothing tuned);
  - Firi's BTC/NOK spread in one snapshot was 1.29%, so a round trip costs about 2.7% with the fee;
  - the real engine on invented no-edge data lost about what it paid in fees.
- **Built (code and tests only; nothing live):**
  - `agent/execution`: strategy `rule-1.0`, the engine, the simulated exchange, the Firi adapter (signature checked
    against Firi's reference implementation), fictional demo data; 24 tests;
  - 12 mutation guards in area `execution`;
  - `web/`: the website, on fictional data only.
- **Next:** the owner creates the Firi key and stores it as secrets, then storage and a dry run, then the first order.
- **Nothing** in the prediction engine, the frozen models, the direction track, the checkpoints, the holdout, the
  schema, roles, policies or workflows changed.

**2026-11-15 — the low-frequency redesign: investigation, E038, plan (the owner's brief; no production change).**
- **The brief:** specialise the trader for at most 1 or 2 trades a day, choose between them on evidence, set measurable
  test goals, plan, and implement nothing major first. **The owner's rule: any move to real money is a separate,
  explicitly approved stage.** The owner also said the brief may contain untrue statements, to be checked, not assumed.
- **Verified:**
  - Firi's fee is 0.7% on each buy and each sell (official price list); its BTC/NOK spread was 0.9–1.3% (a public
    order-book sampler, no key);
  - its API: limit orders only, no client order id, no documented minimum, and order-history endpoints;
  - rule-1.0's constants as reported; the cap is a rolling-24 h count of fills, held in memory.
  - Found: a NaN move-size probability gives full size (`min(1.0, nan)` is 1.0), and a risk exit consumes allowance.
- **E038** (registered `86393c3` before its code `3748bba`): execution policies on development data. The first launch
  stopped at its exactness gate on a timestamp-unit defect in the loader (pandas parsed microseconds), fixed in
  `d2ebcba` before any result existed. Run once: the lean simulator reproduces the production engine bit for bit
  (30 of 30). The engine comparison lives in `tools/e038_low_frequency.py`, so the isolation test stays untouched.
- **Results** (1.25% a side, Firi realistic):
  - rule-1.0 at 4 / 2 / 1 per 24 h lost ~93% in both periods;
  - no selection design was supported (strong scores only −3% / −24%, intervals include zero);
  - a correctly priced cost gate never traded;
  - no policy beat random timing in both periods;
  - persistence and strength carry no directional information.
  - **1 vs 2 cannot be chosen on predictive grounds; the default is 1 per rolling 24 h, as a cost decision.**
  - Live record, descriptive only: rule-1.0 −36%, strong scores only −10%, the gate 0%, buy-and-hold −20%.
- **The plan** (`docs/platform/LOW_FREQUENCY_PLAN.md`):
  - the recommended design is `lf-1.0`: assess hourly, act only when the expected return over a stated horizon clears
    the full round trip at its lower 95% bound, keep risk exits outside the allowance, and record every opportunity;
  - with today's evidence it does not trade;
  - it sets the test goals and the go/no-go gates G1–G5, the roadmap L0–L8, and the owner's decisions D1–D6.
- **Nothing** in production, the database, the workflows, the prediction engine, the frozen models, the direction
  track, the checkpoints or the holdout changed. `research/HOLDOUT_ACCESS.log` does not exist.

**2026-11-15 (evening) — direction at trading horizons: E039 (the owner's direction brief; research only).**
- **The brief:** make this session's focus the direction predictor; review, plan, then do a lot of safe backtesting.
  Earlier the same evening the owner asked to finish the unfinished background task (the Firi spread sampler, 9 of
  36 samples before the PC shut down); it was restarted for the remaining 27.
- **The gap found:** every directional experiment had sampled hourly rows and stopped at 168 h, while E038 showed that
  only multi-week holds can cover Firi's costs.
- **E039** (registered `6600440` before its code `909923d`; run once, 320 s): daily samples, horizons 1 / 7 / 30 days;
  development data only; side data only through the reviewed route.
  - The gate: the 200-day rule reproduced E038's C3 exactly (10 of 10).
  - **0 of 42** signal tests survive Holm; the best is the 1-day reversal (−0.074 / −0.064).
  - The map: **momentum in 2018–23** (28-day lookback, 3–14 days, ρ +0.07 to +0.14) and **reversal in 2024–25** (182-day
    lookback, 30 days, −0.42). Trend is a regime property, not a stable predictor.
  - The walk-forward logistic is **worse than the base rate** in 2020–23 (−0.027 [−0.043, −0.012]): NOT_SUPPORTED.
  - No trading candidate. Low-turnover rules (the 50/200 crossover +366% / +41% at 1.25% a side) survive the costs but
    trail buy-and-hold and do not beat random timing in 2024–25; fast rules lose.
  - Large 30-day falls: no reliable difference by trend state; 2024–25 had one such day.
- **Conclusion** (`research/DIRECTION_TRADING_HORIZONS_2026-11-15.md`):
  - from 1 hour to 30 days, the only direction effect with the same sign in both periods is short-term reversal, far
    below costs;
  - no further broad search on these candles is justified;
  - the one path with real potential is new information collected prospectively (owner's decision);
  - the registered readings stay the arbiter.
- **Nothing** live, frozen or registered changed; the blind direction track was not read; `research/HOLDOUT_ACCESS.log`
  does not exist.

**2026-11-15 (kveld) — eierens beskyttelsesmål: E040 (prosjektspråket er norsk bokmål fra nå av).**
- **Eierens mål (alternativ 2):** med Firis kostnader skal systemet ikke tape i minst 75 % av periodene (5 og 30 dager,
  fersk start), uansett om Bitcoin stiger eller faller, og helst tjene når det stiger. Positiv snittavkastning kreves
  også, så kontanter alene ikke består.
- **Beskrivende grunnlag først:** NOK 300 med dagens modell 9.–14. november ga 289,66 kr (kjøp og hold 270,14 kr). Over
  tre stigende måneder i 2025 tapte den 41–42 %. Med én beslutning om dagen ga den +3,6 % (kjøp og hold +28 %).
- **E040** (registrert `b223385` før koden `87bd199`; kjørt én gang, 296 s): 104 daglige regler i åtte familier, tre
  Firi-kostnader, port 10 av 10.
  - **Én regel består i begge periodene: utbruddsregelen 55/20** (kjøp ved ny 55-dagers topp, selg ved ny 20-dagers
    bunn).
  - 30-dagersperioder uten tap: 78 % / 75 %. 5-dagersperioder: 87 % / 85 %.
  - Snitt +2,9 % / +3,2 % per 30 dager. Netto +580 % / +44 % mot kjøp og hold +562 % / +139 %. Maks fall 43 % / 23 %.
  - Merket **«eksponering»**: tilfeldig timing med samme eksponering gir 71–74 %, og regelen tjener bare i 28 % av
    30-dagersperiodene.
  - Dagens modell klarer 7–36 %.
- **Neste steg, på eierens godkjenning:** registrert papirhandel framover med 55/20-regelen. Den kan starte straks, fordi
  den bare trenger 55 dager live historikk. Ekte penger først etter en egen godkjenning.
  Rapport: `research/BESKYTTELSESMAAL_2026-11-15.md`.
- **Ingenting** live, frosset eller registrert endret; holdout-perioden ikke rørt; `research/HOLDOUT_ACCESS.log` finnes ikke.

**2026-11-16 — E041 (move-size-størrelse) og E042 (papirhandel med 118 strategier) satt i gang (eierens godkjenning).**
- **Eierens ønske (2026-11-15):** papirhandel med mange metoder, hver med egen regnskapsbok; prøve om mer forventet
  bevegelse bør gi mer penger inn; snakk med eieren på enkel norsk, men uten å ta prosjektet mindre seriøst
  (eierens presisering 2026-11-16).
- **E041** (registrert `0281953`, kode `5581498`, kjørt én gang, 77 s; port mot E040: avvik 0,0):
  - mer penger ved stor forventet bevegelse (msmore) gjør det **dårligere** for 3 av 4 grunnregler. Utbrudd 55/20:
    30-dagersperioder uten tap 77 % / 75 % → 73 % / 71 %, og snittet per 30 dager +3,1 % → +0,4–0,8 %;
  - msless er også dårligere, fordi en størrelse som endres daglig gir flere handler med Firis kostnader;
  - størrelse etter volatilitet (vol) endrer lite.
- **E042, papirhandelen** (registrert `0281953`):
  - **Programmet:** `agent/papertrade/` (motor, strategisett pt-1.0, daglig steg), egne tabeller `paper_days`,
    `paper_ledger` og `paper_errors` (bare tillegg, RLS, API-rollene uten rettigheter, `bitcoin_agent` SELECT/INSERT,
    34 policyer), og et steg i `hourly.yml` som aldri kan få jobben til å feile.
  - **Strategiene:** 118 strategier × to bøker á 500 kr: «modell» (Binance-sluttkurs, 1,25 % per side) og «firi» (Firis
    ask/bid, 0,7 % gebyr).
  - **Daglig drift:** én beslutning per UTC-dag, bare innen 6 timer etter sluttkursen. Første dag: 2026-11-16, behandlet
    ved 00:12 UTC 2026-11-17.
  - **Tørrkjøring mot det live registeret** (bare lesing): 58 dager historikk, 65 av 118 strategier aktive (resten
    venter på lengre historikk), Firis kurs hentet.
  - **Oversikt for eieren:** `python -m agent.papertrade.run --status`.
  - **Avlesninger:** 90 / 180 / 365 dager. Ingen ekte penger uten en egen godkjenning.
- **Ingenting** i prediksjonsmotoren, de frosne modellene, retningssporet, sjekkpunktene eller holdout-perioden er endret.
- **E042 tillegg 1 (samme dag, før første papirdag; eierens ønske: papirhandelen skal lære mest mulig):** grunnen til
  hver handel (`paper_ledger.reason`), alle dagens inndata i `paper_days.inputs`, og hver time Firis ordrebok
  (`firi_quotes`: kurser, hva 500 kr koster gjennom boken, dybde) og offentlige handler (`firi_trades`, like handler
  med løpenummer). Ingen strategi, bok eller avlesning endret; stoppregelen utvidet til Firis ordrebok og historikk.
  Lagt inn live i én transaksjon 16:39 UTC (rollesjekk eksakt, 38 policyer; sikkerhet OK, 18 tabeller) før koden.
- **Mobilsiden for papirhandelen (eierens ønske samme dag):** `web/papir/` (myk, mørk «krypto»-stil, mobil først;
  oversikt over alle 118 kontoene med ringer og smultring, beste/svakeste, grupper, Firi-markedet; kontoside med
  verdidiagram mot kjøp og hold, kjøp/salg-markører og trådkors). Dataene er ett dokument, «paper-state 1»
  (`agent/papertrade/snapshot.py`); i dag vises bare den OPPDIKTEDE demoen (`python -m agent.papertrade.demo`, den
  ekte motoren på syntetiske 2030-kurser).
- **Ekte tall på mobilsiden (eierens godkjenning samme kveld):** `paper_snapshot` (én rad, skrevet hver time av
  papirsteget) er den ENESTE papirtabellen som kan leses utenfra, og bare av Control Center-kontoen med to trinn (samme
  regel som rapporttabellene; sikkerhetssjekken `PAPER_READ_TABLES`, live 17:23 UTC, `e857777` + `7746a59`). Siden
  logger inn mot Supabase uten tredjepartskode (`web/papir/auth.js`) og publiseres gratis på GitHub Pages
  (`.github/workflows/pages.yml`; `tools/pages_config.py` nekter en hemmelig nøkkel). **Venter på eieren:**
  `docs/ops/open_user_actions.md` punkt 9.

**2026-11-16 (kveld) — eierens nye fokus: retning, særlig når Bitcoin faller; plan i `research/RETNINGSPLAN_2026-11-16.md`.**
- **Eierens ord:** forbedre hvilken vei Bitcoin går innenfor lyset vi bruker, både opp og ned, men mest ved fall, der
  systemet er svakt. Målet er lønnsomhet; vi tar oss tid. Eieren vil også at sider fremover får papirsidens design, og
  at jeg jobber selvstendig.
- **Diagnose** (beskrivende, `python tools/falls_diagnosis.py`, 1 385 timer; blinde retningssporet ikke lest):
  - på 1 time er signalet ikke bedre enn tilfeldig i noen retning;
  - på 24 timer kom KJØP oftere før fall (steg 38,7 % mot 46,5 %; ~57 uavhengige døgn);
  - signalet jager bevegelsen: SELG i 73 % etter en time med fall over 0,5 %, men neste time stiger i 50 %; dominert
    av chart_pattern.
- **Planen:** et fast målebånd (treff ved fall, varsling av fall minus varsling av stigning, fallfangst, Firi-kostnader,
  tilfeldig timing med samme eksponering); en trakt med sju porter fra idé til ekte penger; kandidater rangert: A
  beslutningslaget (etter 2 000 timer), B ny informasjon om fall samlet framover (terminmarked, opsjoner, ordrebok),
  C lengre beslutninger.
- **Eierens ja samme kveld til A, B og C** (også handel over dager, timeprediksjon som byggestein).
- **Kildesjekken** (`tools/source_probe.py` og arbeidsflyten «Kildeprøve» fra GitHubs servere): OKX, Deribit, Kraken
  Futures, Hyperliquid, Bitfinex og Binance-speilets ordrebok svarer; Binance-termin (451), Bybit og BitMEX (403) er
  stengt fra USA.
- **Innsamling framover** (`agent/context`, `python -m agent.context.run [--status]`, steget «Market context» i
  timesjobben): én rad per kilde og time i `context_hourly` (feil i `context_errors`), bare tillegg, lukket utenfra,
  ~22 MB i året, kan aldri stoppe jobben. Punkt i tid via `fetched_at`; ses ikke mot utfall før et registrert
  eksperiment. Status i `research/RETNINGSPLAN_2026-11-16.md` §7.
- **E043 (samme kveld; registrert 9a67dea, øyeblikksbilder e3ff801, kode bd45d5f, kjørt én gang):** Deribit DVOL,
  Bybit åpne posisjoner og Bitfinex belånte posisjoner, hentet bare til 2025-06-30. **0 av 10 SUPPORTED**
  (4 INCONCLUSIVE, 6 NOT_SUPPORTED). Spor framover: fryktpremien på 1 t (+3,4 pp, alle 5 år, Holm p 0,41) og
  DVOL-endringen på døgn (−18 pp, svært bredt). Ingen varianter på historikken.
- Ingenting i prediksjonen, de frosne modellene, sporene, sjekkpunktene eller holdout-perioden er endret.

**2026-12-02 — statussjekk etter to uker; retningssporets første titt; E044, kontoer som følger signalet hver time.**
- **Driften (2026-11-16 20:00 → 12-02 13:00 UTC):**
  - 378 av 378 timer lagret, ingen mangler; 0 feil på begge skyggesporene;
  - papirhandelen: 16 dager (11-16 → 12-01), 0 feil, mobilsidens dokument oppdatert hver time;
  - markedskonteksten: 379 timer per kilde (Deribit 376, tre HTTP-feil 11-27);
  - Firi-loggen: 382 timer og 4 566 handler.
- **API-kredittene gikk tomme:** 22 timer (2026-11-30 22:00 → 12-01 19:00 UTC) ble lagret uten nyhetsscore og
  forklaring («credit balance is too low»). Radene er merket, og alt etter det er i orden.
  - Det påvirker bare nyhetene: ~22 færre brukbare timer til nyhetsdommen.
  - Prediksjonen, skyggesporene, papirhandelen og innsamlingen bruker ikke AI og er urørt.
- **Retningssporets 1 000-timers første titt** (E034), tatt i første økt etter at størrelsen ble nådd, som registrert.
  Integriteten er 9/9. Den er bare marginalt bedre enn grunnraten: Brier +0,00051 [−0,00126, +0,00212], AUC 0,516.
  Ingen dom (`research/monitoring/direction_checkpoint_1000h.md`).
- **Hvorfor 106 av 118 papirkontoer var uendret:** ingen av dem hadde handlet.
  - 53 venter på lang nok historikk;
  - resten handler bare når en betingelse slår til, og Bitcoin falt 8 %;
  - A-familien (signalet kl. 23) fikk aldri et KJØP.
- **E044 (registrert `2963e84` før koden; eierens ønske):** to timekontoer, «Følger signalet · alt inn/ut» og
  «Følger signalet · etter styrke».
  - Bøkene er modell og Firi, pluss en nullkost-referanse.
  - Egen tabell `paper_signal_ledger`, med kontoene på mobilsiden.
  - Ingen konto er fjernet.
- **Ukerevisjonen er forfalt** siden ≈ 2026-11-18; ikke kjørt i dag.

## Research phase — rules and decisions (2026-09-19)

The user's research brief (from ChatGPT, reviewed and adopted) governs everything after Phase 1. Its order is binding: **fix → prove the fixes → evaluate what exists → improve only on evidence.** Decisions already made:

- **Time split** is defined in `research/EXPERIMENTS.md`. The **final holdout (2025-07-01 → 2026-08-19) is sealed** — never inspected, tuned on, or used to pick anything; evaluated once at the very end. The 30 days before go-live are a contaminated buffer (seen once). The live record from 2026-09-19 is the ultimate test.
- **Primary horizon is NOT decided.** Evaluate 1h, 6h, 24h (and 72h, 168h) with one consistent framework; choose on evidence.
- **Targets:** both binary direction (UP/DOWN) and three-class (UP/NEUTRAL/DOWN) with an explicit, configurable, documented definition (reference = close at cutoff; outcome = close of the candle opening at as_of+H; threshold fixed-% vs volatility-scaled to be tested, not assumed).
- **Free data only.** Anything paid, revised-after-the-fact, or without trustworthy historical timestamps is UNAVAILABLE/UNSAFE — never fabricated. Historical news is UNAVAILABLE (no archive; an LLM's training knowledge would leak).
- **Feature-group order** (after the baseline is evaluated, one at a time): volatility → regime → derivatives → macro → on-chain → news → microstructure → social; data quality overrides the order.
- **Experiment log:** `research/EXPERIMENTS.md` + one JSON per experiment in `research/experiments/`. Exploratory vs confirmatory is always stated.
- **Do not change** scoring formulas, weights, thresholds, or prompts until the corrected baseline (pipeline 0.2.0, scoring 0.1.0) has been evaluated against simple baselines with uncertainty, per year and per regime. Scoring 0.1.0 is the thing under test.
- **Confidence** stays a labelled heuristic until calibrated on validation data (Brier, log loss, reliability buckets with intervals) — never presented as a probability before then.
- **Overlapping outcome windows** (hourly predictions, multi-hour horizons) mean n hours ≠ n independent trials: use block bootstrap for uncertainty and an embargo ≥ horizon at any train/validation boundary once anything is fitted.
- The AI's roles stay separated (news → structured score; explanation after the decision) and must themselves be tested (schema reliability, faithfulness of explanations, whether news adds information beyond simpler alternatives).

**Research state (2026-09-20, E000–E009; details in `research/ROADMAP.md`, `research/EXPERIMENTS.md`):** Phases 1–5, 7, 8, 8A complete. 47 candidate features tested fit-free across volatility, regime, derivatives, macro, on-chain and microstructure: **no directional feature is usable**; a consistent but tiny 1–6h *reversal* family exists (momentum, volume, taker-buy share; |ρ| ≤ 0.05); **move size is predictable** (recent volatility ρ up to 0.45, trade intensity up to 0.30, plus a time-of-day effect). Live watch list for confirmatory re-tests: funding rate (24h contrarian, held 2019–23), dollar/yield 5-day changes (168h negative) *(withdrawn 2026-10-17: E006 is void, because the stored macro snapshot held quarterly/monthly bars read as daily closes, up to ~3 months early)*. AI components verified (E009): news scorer reliable with a small order-sensitivity bias; explainer faithful and provably decision-neutral. **Phase 6 done (E010: walk-forward bench verified, 5/5 checks).** **Phase 9 experiments done, report pending:** E011 (direction, fitted logistic, 15 walk-forward runs) — no pass anywhere; no combinable directional signal exists in the free data. E012 (move size, fitted logistic) — **pass at 1h** (Brier −15%/−9% vs base rate, ρ 0.45/0.36 with realised move size, both periods), 6h near-miss, 24h no. The deliverable is therefore calibrated *uncertainty* (how big the next hour's move is likely to be) plus HOLD-heavy signals; direction stays ≈ base rate. **2026-09-21 (evening) — backend hardening A–M, security, performance and the readiness gate done in one pass** (`research/ROADMAP.md` → "Backend hardening roadmap", `docs/research/readiness_gate.md`): live shadow record of the move-size model running from GitHub (own table `shadow_move_size`, frozen artefact `move_size_1h_v1`), parity 44/44, data layer hardened (schema checks, staleness rule, bounded calls), failure modes tested and documented, idempotency proven on real Postgres, database invariants + append-only triggers applied live, reproducibility demonstrated, versioning guards (golden scoring pin, feature fingerprint, artefact hash, schema version 3), drift monitor, LLM robustness tests, security audit, requirements pinned. **Open user actions:** healthchecks.io heartbeat; least-privilege DB role; PAT renewal 2027-09-20 *(the first two done 2026-09-25)*. **Holdout: sealed.** **INCIDENT 2026-09-21/22, fixed 2026-09-22 13:0x UTC** (`docs/ops/incident_2026-09-21_shadow_step.md`): the hourly job failed on ~half of all runs for ~17 hours. Only the research shadow step failed — the **live record was never affected** (18/18 predictions in the window, no fallback data, no timestamp violations, parity 62/62); the shadow record lost 8 hours *(7 — corrected 2026-09-27: the 11:00 row is prospective)*, which are **not** backfilled (a recomputed probability would not be prospective). Root cause: the Phase G feature guard hashed values to 12 digits, and GitHub runners differ in the last bits (a 1e-14 difference flips that hash 56% of the time). Fixed by comparing values with `rtol = 1e-6`; shadow failures are now recorded in `shadow_run_errors` instead of failing the job; the watchdog alarms on persistent shadow errors; the weekly report shows them; the prospective rule is now enforced in code. Readiness gate reopened and revised. **Lesson: a guard on meaning must never be a bit-exact comparison across machines, and a research add-on must never be able to fail the job that carries the live record.** **Second, unrelated defect found the same day while reading the weekly report:** the news scorer's `max_tokens` (2048) could not hold an answer for more than ~50 headlines, and the live 24h window grew from 16 to 63 items — so **17 predictions (2026-09-21 20:00 → 2026-09-22 12:00 UTC) were made with news unavailable**; those rows mark themselves (`completeness_score` 0.85, news weight 0, `ai_model_news` NULL, `run_meta.news_error`), so any analysis can find them. Fixed (16384, prompt/schema unchanged so E009 still applies). **The test suite now runs on GitHub's runners on every push** (`.github/workflows/tests.yml`). **Cost note:** AI cost scales with news volume — at ~60 headlines/hour it is roughly $0.02/run (~$15/month), above the original "well under $10/month" estimate; halving it would mean dropping the echoed headline from the news schema, which is a change to the AI's task and needs an E009 re-run, so it awaits the user's decision. Earlier the same day: Phase 9 gated and reported; **Phase 10 closed without optimisation** (nothing to re-weight towards — adjustment 6); **Phase 11 done (E013): Platt scaling chosen by the pre-registered rule**, validation ECE 0.014, ≤ 0.03 every year; **Phase 12 prepared, NOT run** (E014 pre-registered, script dry-run on validation; unsealing needs the user's explicit go-ahead — `research/HOLDOUT_ACCESS.log` must not exist until then); **Phase 13 weekly report built**, first report `research/monitoring/weekly_2026-09-21.md`. The live outcome tracker stores returns as FRACTIONS (0.0044 = +0.44%) despite the column name `pct_change_from_prediction`.

**2026-09-22 (late) — scoring 0.1.0 → 0.2.0, on the user's decision.** A flaw found by reading the live scoring path: "enough history" counted ROWS, so a window containing missing hours was treated as consecutive (a 200-hour average could span 233 hours; the volume category compared the close with whatever candle sat six ROWS back, up to 33 hours off; "the last 20 hours" of trend structure could be 40). **9.26% of replayed hours since 2017 were affected.** Fixed: indicators run on the longest unbroken hourly run ending at the reference candle, the volume reference hour is found by timestamp, trend structure needs 20 real hours, and anything whose hours are missing is **unavailable** rather than wrong; `IndicatorSet` now records `window_hours`/`consecutive_hours`. Formulas, weights and thresholds untouched. **Verified before deploying (E016):** clean hours (62,262) bit-identical, gap-affected hours lose categories (completeness 0.850 → 0.568, 42.5% of signals change), 3.94% of the whole record. **Baseline re-run (E017): conclusion unchanged — no evidence at any horizon**; validation figures identical to E001 (no gap-affected hours there), exploration edges all shrank, and the only interval that had excluded zero (6h exploration) now includes it. Live since the 16:12 UTC run. **Precision work the same day:** pandas' default CSV float parser is not bit-exact (loses ~7e-12); all research loaders now pass `float_precision="round_trip"`, guarded by `tests/test_numeric_precision.py`, and an E016 claim that blamed "CSV precision" was corrected — the true difference was zero. Bootstrap endpoints measured: at 500 resamples they move ±0.03 pp between seeds, so the weekly report now uses 2,000 and states that endpoints are good to ~0.02 pp. Every reported accuracy carries a Wilson interval. **E015 (new signals, fit-free, pre-registered): 0 of 80 tests pass**; the strongest directional consistency the programme has found (`up_streak_6` at 1h, ρ −0.080/−0.060, monotone across 12 streak levels) earns 0.4× the cost of acting — real structure, no usable signal.

## Operating rules from 2026-09-21 (master operating prompt — binding)

- **The final holdout stays SEALED** until the backend readiness gate is met and a final no-access audit passes; opening it is a user decision, never an assumption. `research/HOLDOUT_ACCESS.log` must not exist. Guards: `load_bars` truncates at the holdout unless `allow_holdout=True` with a written reason (logged); `build_frame` only takes holdout candles through that route.
- **Phase 13 is the current stage**, followed by the backend hardening roadmap A–M, security, performance, and the readiness gate — all listed with their meaning in `research/ROADMAP.md` → "Backend hardening roadmap". Do not skip stages; document any reorder before acting. *(Those stages are done; since 2026-09-26 the stage is pre-500h monitoring-only mode, see the top of this file.)*
- **Live move-size shadow record**: the E012 + Platt 1h model runs alongside the live job with its own model version and table; it never changes the BUY/HOLD/SELL decision, never trades, and is judged only after outcomes exist.
- Reports in simple English: WHAT HAPPENED → WHY IT MATTERS → WHAT CHANGED → TESTS → RESULT → PROBLEMS → CURRENT STATE → NEXT; the fixed PHASE COMPLETED block for finished phases; important problems reported immediately.
- "Backend done" is only claimed after the strict readiness gate; it never means "predicts the market". Frontend work later never freezes the backend, and never bends research correctness to a UI need.

## How to run things

All commands from the project folder, using the virtual environment (`.venv\Scripts\python.exe` on Windows):

- `python run.py` — one full analysis, saved to the database (exits early if this hour is already saved). `--no-save` to skip saving.
- `python -m agent.outcome_tracker` — grade past predictions that are old enough.
- `python -m agent.healthcheck --max-age-hours 2` — exit 1 if the newest prediction is stale (used by the workflows). `--ai-failure-body-file FILE` (since 2026-10-17) writes the AI-failure report for the newest saved hour (empty when its AI calls worked); the hourly job's *Heartbeat AI-failure signal* step sends it and holds back the success ping. It never fails.
- `python -m agent.backtest.runner --days 30` — technical-only backtest; CSV lands in `backtests/`. Since 2026-10-14 it refuses, before fetching, any window whose candles (warm-up included) touch the sealed holdout (`research/HOLDOUT_ROUTES.md`); until then it bypassed the guard (E000).
- `python -m agent.research.weekly_report` — the Phase 13 weekly live report (reads the database, small Binance fetch for the paper record; `--no-paper` skips that). Output in `research/monitoring/`. Never writes to live tables.
- `python -m agent.research.live_checkpoint` — the registered prospective checkpoints (`research/LIVE_EVALUATION.md`). Before 500 graded prospective hours it only prints the count and writes nothing; at 500 / 2,000 / 5,000 it reads exactly the first N hours, writes `research/monitoring/checkpoint_<N>h.md/.json` once and never rewrites them. Between checkpoints it only says the last reading exists, so the running count comes from `python -m agent.reporting health` → `checkpoint_progress` (the same selection function).
- `python -m agent.reporting latest|runs|run --hour <ISO>|statistics|health|all [--at <ISO>] [--pretty]`: read-only statistics and run history over the record (`docs/api/reporting_v1.md`). Server-enforced read-only connection; prints JSON; writes nothing. `--at` shows the record exactly as it stood at that moment. Never imported by production code.
- `python -m agent.reporting.incidents record-workflow-run`: records a failed hourly/watchdog run as an incident from the `INCIDENT_*` environment variables the *Reporting snapshot* workflow sets (strictly validated; exit 1 on anything unexpected). Not for manual use.
- `python -m agent.reporting.publish [--dry-run]`: stores the reporting documents in the two private stats caches (`docs/api/stats_access.md`). It runs automatically in the *Reporting snapshot* workflow after each completed hourly or watchdog run (failures included); `--dry-run` computes and stores nothing.
- `python -m agent.direction_shadow.run [--no-save]` / `python -m agent.direction_shadow.outcomes` — the direction shadow track's hourly step and grading (E034; run by the hourly job after the publish step; failures go to `shadow_direction_errors`, exit 0).
- `python -m agent.direction_shadow.health [--status]` — the direction track's own monitor and alert (addendum 2026-10-16). The hourly job runs it after the direction steps: a success ping to its OWN healthchecks.io check (secret `DIRECTION_HEARTBEAT_URL`) when the latest hour has a valid observation, one /fail per incident when an hour is lost for good, nothing for a late but recoverable hour; each lost hour and recovery is recorded once in `shadow_direction_health`. `--status` is read-only. The manual *Direction alert delivery test* workflow sends one labelled test.
- `python -m agent.research.direction_integrity [--no-candles]` — the live direction experiment's integrity, verified blind (addendum 2026-10-16): version and artefact, development-only fit, timestamps and the prospective rule, immutability triggers, probabilities recomputed from stored inputs, no silently skipped hour, grading arithmetic and (with candles) the closes and inputs against the exchange's candles. Read-only; prints counts only; exit 1 on any failure. Part of the weekly audit.
- `python -m agent.research.direction_checkpoint` — the direction track's registered readings (`research/DIRECTION_TRACK.md`). Before a reading is due it prints only operational counts (Amendment 1.1: blind) and writes nothing; at 1,000 / 3,000 / 6,500 eligible hours it writes `research/monitoring/direction_checkpoint_<N>h.md/.json` once.
- `python -m agent.research.checkpoint_precheck [--hours 2000]` — the integrity pre-check before a move-size reading (the master plan's eight requirements: window, frozen model and its input definitions, changes since the last reading, holdout, grading, registered settings and thresholds, reproducibility, deviations). Reads no outcome value, writes nothing, fails closed. Exit 0 = READY, 3 = size not reached, 1 = a mandatory FAIL. Every commit on the checkpoint's path since the last reading needs an evidenced entry in `research/CHECKPOINT_PATH_REVIEWS.json`. Run it first at the 2,000-hour session.
- `python -m agent.research.holdout_eval --dry-run` — proves the Phase 12 script on the validation period. **`--unseal` opens the sealed holdout once and forever — only on the user's explicit go-ahead.**
- **`python tools/gate.py check|ship|push`** — the quality gate and **the only way to commit and push** (`docs/ops/QUALITY_GATE.md`, since 2026-10-16). It stops at the first failing step, reads every exit code itself, commits only after a passed gate and checks that the push landed. Never chain `pytest ...; git commit ...` by hand.
- `python -m pytest tests/` — run the tests (no network or database needed).
- `BITCOIN_AGENT_DB_TESTS=1 python -m pytest tests/integration -q` — tests against real Postgres in a scratch schema it creates and drops (skipped by default): idempotency, the public-API lockdown layer by layer, the least-privilege role (`docs/ops/least_privilege_role.sql`, run as a throwaway role), and the **drift check** — the live database must match what the repository builds. **Run it at every weekly audit** (it is too heavy for the 3-hourly watchdog: it creates and drops a schema), and after any change made in the Supabase dashboard.
- `python -m agent.migrate` — **the only way to change the schema**: applies every schema file listed in `agent/migrate.py` (six since 2026-10-15: `agent/database/schema.sql`, `agent/shadow`, `agent/api`, `agent/reporting`, `agent/database/dispatch_log.sql`, `agent/direction_shadow`) in one transaction, then prints the schema version and the public-API posture. Safe to re-run. For a migration that raises `SCHEMA_VERSION`, run it against the database **before** deploying the code (the job accepts a database ahead of it, never behind). The hourly job never runs schema DDL.
- `python -m agent.database.security` — exit 1 if any table is reachable through Supabase's public API (the watchdog runs it every 3h).
- `python -m agent.database.dispatch_log [--hours 48 --list]` — GitHub's answers to the :12 dispatch, kept 90 days by the `dispatch-response-log` pg_cron job (`docs/ops/external_trigger.md`). Read-only; owner connection.
- `python -m agent.database.role_check [--connected]` — the least-privilege role against `docs/ops/least_privilege_role.sql`; `--connected` also requires this connection to BE `bitcoin_agent` (the watchdog runs it).
- `python tools/dependency_audit.py` — every installed package against OSV.dev; exit 1 on a known vulnerability. Part of the weekly audit.
- `python tools/guard_mutations.py [--only TEXT]` — breaks each guard on purpose and requires the tests to catch it (both controls first). Leaves the tree byte-identical; refuses to run on uncommitted target files.
