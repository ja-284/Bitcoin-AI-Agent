"""
Papirhandelens daglige steg (E042). Ingen ekte penger, ingen nøkkel, ingen konto.

    python -m agent.papertrade.run            # timesjobben: behandler den siste hele UTC-dagen én gang
    python -m agent.papertrade.run --status   # bare lesing: en oversikt over papirhandelen så langt

Hver time forsøker timesjobben dette steget. Det gjør noe bare når den siste hele dagen (23:00-timen lagret) ikke er
behandlet ennå: da regner det ut alle 118 strategienes beslutning for den dagen fra det live registeret, henter Firis
offentlige kjøps- og salgskurs, og skriver én rad per strategi og regnskapsbok i sine egne tabeller, alt i én
transaksjon. Det kan aldri få timesjobben til å feile: feil lagres i paper_errors, og exit-koden er alltid 0.
"""

from __future__ import annotations

import math
import os
import sys
from datetime import datetime, timedelta, timezone

import requests

from agent.papertrade import engine
from agent.papertrade import strategies as S

START_CASH = 500.0
COST_MODEL = 0.0125  # modellboken: 0,7 % gebyr + halve spreaden, per side (E038)
FIRI_FEE = 0.007  # Firis offisielle gebyr, per side (firi.com/no/priser, lest 2026-11-15)
FIRI_TICKER = "https://api.firi.com/v2/markets/BTCNOK/ticker"
FIRI_DEPTH = "https://api.firi.com/v2/markets/BTCNOK/depth"
FIRI_TRADES = "https://api.firi.com/v2/markets/BTCNOK/history?count=1000"
PROBE_NOK = 500.0  # størrelsen papirhandelen handler med; ordreboken gås gjennom for denne summen
INPUT_COLUMNS = ["close", "R1", "R3", "R7", "R14", "R28", "R56", "R84", "R182", "MA20", "MA50", "MA100", "MA200",
                 "X20_100", "X50_200", "TREND", "SIGMA30", "calm", "HI20", "HI55", "LO10", "LO20", "sig23", "vote", "pbar"]
BOOKS = ("modell", "firi")
MAX_DELAY_HOURS = 6  # en dag behandles bare innen 6 timer etter sluttkursen, så Firi-prisen hører til beslutningen

INSERT_DAY = """INSERT INTO paper_days (day, strategy_set, code_commit, close, firi_bid, firi_ask, firi_fetched_at, inputs,
                                        strategies)
                VALUES (%(day)s, %(strategy_set)s, %(code_commit)s, %(close)s, %(firi_bid)s, %(firi_ask)s,
                        %(firi_fetched_at)s, %(inputs)s, %(strategies)s)"""
INSERT_ROW = """INSERT INTO paper_ledger (day, strategy, book, active, desired, size, action, notional, fee, cash, btc, value,
                                          state, reason)
                VALUES (%(day)s, %(strategy)s, %(book)s, %(active)s, %(desired)s, %(size)s, %(action)s, %(notional)s,
                        %(fee)s, %(cash)s, %(btc)s, %(value)s, %(state)s, %(reason)s)"""
INSERT_QUOTE = """INSERT INTO firi_quotes (hour, fetched_at, bid, ask, bid_qty, ask_qty, buy_500_avg, sell_500_avg, depth_bid_nok,
                                         depth_ask_nok)
                  VALUES (%(hour)s, %(fetched_at)s, %(bid)s, %(ask)s, %(bid_qty)s, %(ask_qty)s, %(buy_500_avg)s,
                          %(sell_500_avg)s, %(depth_bid_nok)s, %(depth_ask_nok)s)
                  ON CONFLICT (hour) DO NOTHING"""
INSERT_TRADE = """INSERT INTO firi_trades (traded_at, side, price, amount, n, total, fetched_at)
                  VALUES (%(traded_at)s, %(side)s, %(price)s, %(amount)s, %(n)s, %(total)s, %(fetched_at)s)
                  ON CONFLICT (traded_at, side, price, amount, n) DO NOTHING"""
INSERT_ERROR = """INSERT INTO paper_errors (day, step, error_type, error_message, code_commit)
                  VALUES (%(day)s, %(step)s, %(error_type)s, %(error_message)s, %(code_commit)s)"""


def code_commit() -> str | None:
    return (os.environ.get("GITHUB_SHA") or "")[:64] or None


def firi_quote(get=requests.get):
    """(bid, ask, fetched_at) fra Firis offentlige ticker, eller (None, grunn)."""
    try:
        r = get(FIRI_TICKER, timeout=15)
        r.raise_for_status()
        t = r.json()
        bid, ask = float(t["bid"]), float(t["ask"])
        if not (0 < bid <= ask and (ask - bid) / bid < 0.10):
            return None, f"implausible quote bid {bid} ask {ask}"
        return (bid, ask, datetime.now(timezone.utc)), None
    except Exception as e:  # a missing quote only stops the Firi book for the day
        return None, f"{type(e).__name__}: {str(e)[:300]}"


def _num(x):
    return None if x is None or (isinstance(x, float) and math.isnan(x)) else float(x)


def too_late(day_start, now) -> bool:
    """Dagens sluttkurs kommer ved midnatt UTC etter dagen; senere enn MAX_DELAY_HOURS etter det handles det ikke."""
    close_at = day_start.to_pydatetime() + timedelta(days=1)
    return (now - close_at).total_seconds() > MAX_DELAY_HOURS * 3600


def decide_day(df, specs: dict, i: int, states: dict, quote) -> list[dict]:
    """Rene beregninger: radene som skal skrives for dag-indeks i. `states` = {(strategi, bok): State}."""
    close = float(df["close"].iat[i])
    day = df.index[i].date()
    rows = []
    for name, spec in specs.items():
        w = float(spec["des"][i])
        size = S.size_today(df, spec, i) if spec["mode"] != "full" else None
        act = S.active(df, name, i)
        for book in BOOKS:
            if book == "firi" and quote is None:
                continue
            st = states.get((name, book)) or engine.State(cash=START_CASH)
            if book == "modell":
                r = engine.step(st, w, close, COST_MODEL, size=size, **spec["ov"])
            else:
                bid, ask, _ = quote
                r = engine.step(st, w, close, FIRI_FEE, buy_px=ask, sell_px=bid, mark_px=bid, size=size, **spec["ov"])
            rows.append({"day": day, "strategy": name, "book": book, "active": act, "desired": _num(w), "size": size,
                         "action": r.action, "notional": r.notional, "fee": r.fee, "cash": r.state.cash,
                         "btc": r.state.btc, "value": r.value, "state": r.state.to_json(), "reason": r.reason})
    return rows


def quote_from_depth(depth: dict, fetched_at: datetime, probe: float = PROBE_NOK) -> dict:
    """Beste kurser, mengden der, snittkursen for `probe` kroner gjennom boken og dybden innenfor 1 % av midtkursen."""
    bids = sorted(((float(p), float(q)) for p, q in depth["bids"]), reverse=True)
    asks = sorted((float(p), float(q)) for p, q in depth["asks"])
    if not bids or not asks:
        raise ValueError("empty order book")
    bid, ask = bids[0][0], asks[0][0]
    if not 0 < bid <= ask:
        raise ValueError(f"crossed or empty book: bid {bid} ask {ask}")
    mid = (bid + ask) / 2

    def walk(levels):
        left, btc = probe, 0.0
        for p, q in levels:
            take = min(left, p * q)
            btc += take / p
            left -= take
            if left <= 1e-9:
                return probe / btc
        return None

    return {"hour": fetched_at.replace(minute=0, second=0, microsecond=0), "fetched_at": fetched_at, "bid": bid, "ask": ask,
            "bid_qty": sum(q for p, q in bids if p == bid), "ask_qty": sum(q for p, q in asks if p == ask),
            "buy_500_avg": walk(asks), "sell_500_avg": walk(bids),
            "depth_bid_nok": sum(p * q for p, q in bids if p >= mid * 0.99),
            "depth_ask_nok": sum(p * q for p, q in asks if p <= mid * 1.01)}


def trades_from_history(rows: list, fetched_at: datetime) -> list[dict]:
    """Firis offentlige handler som rader; en ukjent side eller en umulig verdi hoppes over. Firi gir ingen handels-id,
    så helt like handler (samme tid, side, kurs og mengde) får et løpenummer `n` i stedet for å slås sammen."""
    out, seen = [], {}
    for r in rows:
        side = r.get("type")
        if side not in ("bid", "ask"):
            continue
        t = {"traded_at": datetime.fromisoformat(r["created_at"].replace("Z", "+00:00")), "side": side,
             "price": float(r["price"]), "amount": float(r["amount"]), "total": float(r["total"]),
             "fetched_at": fetched_at}
        if t["price"] <= 0 or t["amount"] <= 0:
            continue
        key = (t["traded_at"], side, t["price"], t["amount"])
        seen[key] = t["n"] = seen.get(key, 0) + 1
        out.append(t)
    return out


def record_market(get=requests.get) -> str:
    """Hver time: Firis ordrebok (én rad per time) og de siste offentlige handlene (nye legges til). Bare lesing hos Firi."""
    from agent.database.db import get_connection
    now = datetime.now(timezone.utc)
    depth = get(FIRI_DEPTH, timeout=15)
    depth.raise_for_status()
    quote = quote_from_depth(depth.json(), now)
    hist = get(FIRI_TRADES, timeout=15)
    hist.raise_for_status()
    trades = trades_from_history(hist.json(), now)
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(INSERT_QUOTE, quote)
            cur.execute("SELECT max(traded_at) FROM firi_trades")
            newest = cur.fetchone()[0]
            fresh = [t for t in trades if newest is None or t["traded_at"] >= newest]
            if fresh:
                cur.executemany(INSERT_TRADE, fresh)
        conn.commit()
    return f"Firi market: quote for {quote['hour']:%Y-%m-%d %H}:00, {len(fresh)} recent trades offered"


UPSERT_SNAPSHOT = """INSERT INTO paper_snapshot (id, schema, generated_at, document)
                     VALUES (1, %(schema)s, %(generated_at)s, %(document)s)
                     ON CONFLICT (id) DO UPDATE SET schema = EXCLUDED.schema, generated_at = EXCLUDED.generated_at,
                                                    document = EXCLUDED.document"""


def publish_snapshot() -> str:
    """Papirsidens dokument («paper-state 1») regnet ut på nytt fra de lagrede radene, i den ene raden i paper_snapshot.
    Det eneste papirsiden (web/papir) kan lese, og bare Control Center-kontoen med to trinn kan lese det."""
    from psycopg.types.json import Jsonb

    from agent.database.db import get_connection
    from agent.papertrade import snapshot as P

    with get_connection() as conn:
        days, ledger, quotes, trades, errors, signal = P.read_rows(conn)
        doc = P.build_document(days, ledger, quotes, trades, errors, now=datetime.now(timezone.utc), signal_rows=signal)
        with conn.cursor() as cur:
            cur.execute(UPSERT_SNAPSHOT, {"schema": doc["schema"], "generated_at": doc["generated_at"],
                                          "document": Jsonb(doc)})
        conn.commit()
    return f"page document: {len(doc['days'])} days, {sum(len(b['accounts']) for b in doc['books'].values())} accounts"


def record_error(day, step: str, err: BaseException | str) -> None:
    from agent.database.db import get_connection
    etype = type(err).__name__ if isinstance(err, BaseException) else "Note"
    try:
        with get_connection() as conn, conn.cursor() as cur:
            cur.execute(INSERT_ERROR, {"day": day, "step": step, "error_type": etype[:200],
                                       "error_message": str(err)[:2000], "code_commit": code_commit()})
            conn.commit()
    except Exception as e:  # never fail the job, not even here
        print(f"paper trading: could not record the error ({type(e).__name__}): {err}")


def run_once() -> str:
    import psycopg
    from psycopg.types.json import Jsonb

    from agent.database.db import get_connection

    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT as_of, close_price, signal, overall_score FROM predictions "
                        "WHERE pipeline_version = '0.2.0' ORDER BY as_of")
            pred = cur.fetchall()
            cur.execute("SELECT as_of, p_calibrated FROM shadow_move_size WHERE status = 'ok' ORDER BY as_of")
            shadow = cur.fetchall()
            df = S.daily_frame(pred, shadow)
            i = len(df) - 1
            day = df.index[i].date()
            cur.execute("SELECT 1 FROM paper_days WHERE day = %s", (day,))
            if cur.fetchone():
                conn.rollback()
                return f"{day}: already done"
            if too_late(df.index[i], datetime.now(timezone.utc)):
                conn.rollback()
                return f"{day}: too late to trade on (more than {MAX_DELAY_HOURS} h after its close); no decision"
            specs = S.strategy_set(df)
            cur.execute("SELECT DISTINCT ON (strategy, book) strategy, book, state FROM paper_ledger "
                        "ORDER BY strategy, book, day DESC")
            states = {(s, b): engine.State(**st) for s, b, st in cur.fetchall()}
            quote, qerr = firi_quote()
            rows = decide_day(df, specs, i, states, quote)
            inputs = {c: _num(df[c].iat[i]) for c in INPUT_COLUMNS if c in df.columns}
            inputs.update({"history_days": int(len(df)), "firi_error": qerr})
            for r in rows:
                r["state"] = Jsonb(r["state"])
            try:  # a concurrent run (a backup slot) may have written the same day a moment earlier
                cur.execute(INSERT_DAY, {"day": day, "strategy_set": S.STRATEGY_SET, "code_commit": code_commit(),
                                         "close": float(df["close"].iat[i]), "firi_bid": quote[0] if quote else None,
                                         "firi_ask": quote[1] if quote else None,
                                         "firi_fetched_at": quote[2] if quote else None,
                                         "inputs": Jsonb(inputs), "strategies": len(specs)})
                cur.executemany(INSERT_ROW, rows)
            except psycopg.errors.UniqueViolation:
                conn.rollback()
                return f"{day}: another run wrote it first"
        conn.commit()
    if qerr:
        record_error(day, "firi_quote", qerr)
    trades = sum(1 for r in rows if r["action"] != "NONE")
    return f"{day}: {len(specs)} strategies, {len(rows)} ledger rows, {trades} paper trades, Firi {'ok' if quote else 'missing'}"


def status() -> int:
    """Bare lesing: hvordan papirhandelen står (for eieren og den ukentlige gjennomgangen)."""
    from agent.database.db import get_connection
    with get_connection() as conn:
        conn.read_only = True
        with conn.cursor() as cur:
            cur.execute("SELECT count(*), min(day), max(day) FROM paper_days")
            n, first, last = cur.fetchone()
            cur.execute("SELECT count(*) FROM paper_errors")
            errors = cur.fetchone()[0]
            print(f"Papirhandel {S.STRATEGY_SET}: {n} dager behandlet ({first} til {last}), {errors} feil lagret.")
            for book in BOOKS:
                cur.execute("SELECT DISTINCT ON (strategy) strategy, value, active, (state->>'trades')::int FROM paper_ledger "
                            "WHERE book = %s ORDER BY strategy, day DESC", (book,))
                rows = sorted(cur.fetchall(), key=lambda r: -r[1])
                if not rows:
                    continue
                print(f"\nBok «{book}» ({len(rows)} strategier, startverdi 500):")
                for s, v, a, t in rows[:10]:
                    print(f"  {s:40s} {v:9.2f}  handler {t:3d}{'' if a else '  (ikke aktiv ennå)'}")
                print("  ...")
                for s, v, a, t in rows[-3:]:
                    print(f"  {s:40s} {v:9.2f}  handler {t:3d}{'' if a else '  (ikke aktiv ennå)'}")
        conn.rollback()
    return 0


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    if "--status" in argv:
        return status()
    try:
        print("paper trading:", record_market())
    except Exception as e:  # the market log is for learning; it must never stop the decision or the job
        print(f"paper trading: market log failed ({type(e).__name__}): {e}")
        record_error(None, "market", e)
    try:
        print("paper trading:", run_once())
    except Exception as e:  # the hourly job must never fail because of paper trading
        print(f"paper trading failed ({type(e).__name__}): {e}")
        record_error(None, "run", e)
    try:  # E044: the accounts that follow the signal every hour (after the market log, so the Firi quote is fresh)
        from agent.papertrade.signal import run_signal
        print("paper trading:", run_signal())
    except Exception as e:
        print(f"paper trading: signal accounts failed ({type(e).__name__}): {e}")
        record_error(None, "signal", e)
    try:  # after the decision, so the page shows it; a failure here never touches the ledgers or the job
        print("paper trading:", publish_snapshot())
    except Exception as e:
        print(f"paper trading: page document failed ({type(e).__name__}): {e}")
        record_error(None, "snapshot", e)
    return 0


if __name__ == "__main__":
    sys.exit(main())
