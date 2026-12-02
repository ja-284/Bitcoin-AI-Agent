"""
Papirkontoer som følger systemets signal hver time (E044, research/experiments/E044_signal_following.json, registrert
i 2963e84 før denne koden; eierens ønske 2026-12-02). Ingen ekte penger.

  S_signal_all    «Følger signalet · alt inn/ut»: KJØP → alt i Bitcoin, SELG → alt selges, HOLD → behold.
  S_signal_score  «Følger signalet · etter styrke»: andelen i Bitcoin følger timens score i trinn på 25 %.

Tre bøker per konto: «modell» (Binance-sluttkursen, 1,25 % per side), «firi» (Firis ask/bid hentet etter signalets
informasjonsgrense, 0,7 %) og «nullkost» (Binance-sluttkursen uten kostnad: en referanse som skiller signalet fra
kostnadene). Regnestykket er papirmotorens (engine.step), som E042 bruker.

Én beslutning per prediksjonstime, i rekkefølge, bare hvis kjøringen skjer senest 2 timer etter informasjonsgrensen
(as_of + 1 t). Ellers ingen beslutning den timen. Ingenting fylles inn bakover.
"""

from __future__ import annotations

import math
from datetime import datetime, timedelta, timezone

from agent.papertrade import engine

SIGNAL_SET = "ps-1.0"
STRATEGIES = ("S_signal_all", "S_signal_score")
BOOKS = ("modell", "firi", "nullkost")
COSTS = {"modell": 0.0125, "firi": 0.007, "nullkost": 0.0}
START_CASH = 500.0
WINDOW = timedelta(hours=2)
HOUR = timedelta(hours=1)

INSERT_SIGNAL_ROW = """INSERT INTO paper_signal_ledger (hour, strategy, book, strategy_set, signal, score, target,
                                                        price_buy, price_sell, price_mark, action, notional, fee,
                                                        cash, btc, value, reason, state, code_commit, price_at)
                       VALUES (%(hour)s, %(strategy)s, %(book)s, %(strategy_set)s, %(signal)s, %(score)s, %(target)s,
                               %(price_buy)s, %(price_sell)s, %(price_mark)s, %(action)s, %(notional)s, %(fee)s,
                               %(cash)s, %(btc)s, %(value)s, %(reason)s, %(state)s, %(code_commit)s, %(price_at)s)"""


def score_level(score: float) -> float:
    """Målandelen for «etter styrke»: 0,5 + score / 0,30, klippet til [0, 1], rundet til nærmeste 0,25 (halv opp)."""
    raw = min(1.0, max(0.0, 0.5 + score / 0.30))
    return math.floor(raw * 4 + 0.5) / 4


def decide(strategy: str, signal: str, score: float) -> tuple[float, float | None]:
    """(w, size) for engine.step. w: 1 eie, 0 kontanter, NaN behold. size: None = hel-inn/hel-ut, ellers målandelen."""
    if strategy == "S_signal_all":
        return {"BUY": 1.0, "SELL": 0.0}.get(signal, float("nan")), None
    if strategy == "S_signal_score":
        level = score_level(score)
        return (1.0 if level > 0 else 0.0), level
    raise ValueError(strategy)


def prices_for(book: str, close: float, quote: tuple | None) -> tuple[float, float, float] | None:
    """(kjøp, salg, verdi). Firi-boken uten kurs: None (ingen beslutning i den boken denne timen).
    `quote` = (bid, ask) eller (bid, ask, hentet)."""
    if book == "firi":
        if quote is None:
            return None
        bid, ask = quote[0], quote[1]
        return ask, bid, bid
    return close, close, close


def step_hour(states: dict, hour: datetime, signal: str, score: float, close: float,
              quote: tuple | None, commit: str | None = None) -> list[dict]:
    """Rene beregninger for én prediksjonstime: radene som skal skrives. `states` = {(strategi, bok): State}."""
    rows = []
    for strategy in STRATEGIES:
        w, size = decide(strategy, signal, score)
        for book in BOOKS:
            px = prices_for(book, close, quote)
            if px is None:
                continue
            buy_px, sell_px, mark_px = px
            st = states.get((strategy, book)) or engine.State(cash=START_CASH)
            r = engine.step(st, w, close, COSTS[book], buy_px=buy_px, sell_px=sell_px, mark_px=mark_px, size=size)
            rows.append({"hour": hour, "strategy": strategy, "book": book, "strategy_set": SIGNAL_SET, "signal": signal,
                         "score": float(score), "target": size if size is not None else (None if math.isnan(w) else w),
                         "price_buy": buy_px, "price_sell": sell_px, "price_mark": mark_px, "action": r.action,
                         "notional": r.notional, "fee": r.fee, "cash": r.state.cash, "btc": r.state.btc,
                         "value": r.value, "reason": r.reason, "state": r.state.to_json(), "code_commit": commit,
                         # når prisen gjaldt: Firi-kursens hentetid, ellers informasjonsgrensen (Binance-sluttkursen)
                         "price_at": (quote[2] if book == "firi" and len(quote) > 2 else hour + HOUR)})
    return rows


def due_hours(predictions: list[tuple], done: set, now: datetime) -> list[tuple]:
    """Prediksjonstimer som skal behandles nå: ikke gjort, og kjøringen er senest 2 t etter informasjonsgrensen."""
    newest = max(done) if done else None  # aldri en time før en som allerede er bestemt (tilstanden går bare framover)
    return [p for p in sorted(predictions, key=lambda p: p[0])
            if p[0] not in done and (newest is None or p[0] > newest) and p[0] + HOUR <= now <= p[0] + HOUR + WINDOW]


def run_signal(now: datetime | None = None) -> str:
    import psycopg
    from psycopg.types.json import Jsonb

    from agent.database.db import get_connection
    from agent.papertrade.run import code_commit

    now = now or datetime.now(timezone.utc)
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT as_of, signal, overall_score, close_price FROM predictions "
                        "WHERE pipeline_version = '0.2.0' AND as_of >= %s ORDER BY as_of", (now - HOUR - WINDOW - HOUR,))
            preds = cur.fetchall()
            cur.execute("SELECT DISTINCT hour FROM paper_signal_ledger WHERE hour >= %s", (now - HOUR - WINDOW - HOUR,))
            done = {r[0] for r in cur.fetchall()}
            cur.execute("SELECT max(hour) FROM paper_signal_ledger")
            newest = cur.fetchone()[0]
            if newest is not None:
                done.add(newest)
        conn.rollback()
    todo = due_hours(preds, done, now)
    if not todo:
        return "signal accounts: nothing due"
    commit, written, missing_firi = code_commit(), 0, []
    for as_of, signal, score, close in todo:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT DISTINCT ON (strategy, book) strategy, book, state FROM paper_signal_ledger "
                            "WHERE hour < %s ORDER BY strategy, book, hour DESC", (as_of,))
                states = {(s, b): engine.State(**st) for s, b, st in cur.fetchall()}
                cur.execute("SELECT bid, ask, fetched_at FROM firi_quotes WHERE fetched_at >= %s AND fetched_at <= %s "
                            "ORDER BY fetched_at DESC LIMIT 1", (as_of + HOUR, now))
                q = cur.fetchone()
                quote = (float(q[0]), float(q[1]), q[2]) if q else None
                rows = step_hour(states, as_of, signal, float(score), float(close), quote, commit)
                for r in rows:
                    r["state"] = Jsonb(r["state"])
                try:  # a concurrent run (a backup slot) may have written the same hour a moment earlier
                    cur.executemany(INSERT_SIGNAL_ROW, rows)
                except psycopg.errors.UniqueViolation:
                    conn.rollback()
                    continue
            conn.commit()
            written += 1
        if quote is None:  # bare for en time denne kjøringen faktisk skrev, og straks, så notatet ikke går tapt
            from agent.papertrade.run import record_error
            missing_firi.append(as_of)
            record_error(None, "signal_firi", f"no Firi quote fetched after the cutoff for hour {as_of:%Y-%m-%d %H}:00; "
                         "the Firi book stood still")
    return f"signal accounts: {written} hour(s) decided" + (f"; Firi book skipped {len(missing_firi)}" if missing_firi else "")
