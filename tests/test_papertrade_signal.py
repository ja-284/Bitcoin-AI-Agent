"""
E044: papirkontoene som følger signalet hver time (agent/papertrade/signal.py), uten database. Trinnene for «etter
styrke», regnestykket i hver bok (modell, Firi, nullkost), at HOLD beholder, at Firi-boken står stille uten kurs,
2-timersregelen, og at mobilsidens dokument viser kontoene riktig.
"""

import math
from datetime import date, datetime, timedelta, timezone

import pytest

from agent.papertrade import engine
from agent.papertrade import run as R
from agent.papertrade import signal as G
from agent.papertrade import snapshot as P

UTC = timezone.utc
H = timedelta(hours=1)
T0 = datetime(2030, 1, 1, 10, tzinfo=UTC)


@pytest.mark.parametrize("score,level", [(-0.5, 0.0), (-0.15, 0.0), (-0.1126, 0.0), (-0.1125, 0.25), (-0.05, 0.25),
                                         (-0.0375, 0.5), (0.0, 0.5), (0.0374, 0.5), (0.0375, 0.75), (0.1124, 0.75),
                                         (0.1125, 1.0), (0.15, 1.0), (0.9, 1.0)])
def test_the_strength_ladder_is_the_registered_one(score, level):
    assert G.score_level(score) == level


def test_decisions_per_strategy():
    assert G.decide("S_signal_all", "BUY", 0.2) == (1.0, None) and G.decide("S_signal_all", "SELL", -0.2) == (0.0, None)
    w, size = G.decide("S_signal_all", "HOLD", 0.0)
    assert math.isnan(w) and size is None
    assert G.decide("S_signal_score", "HOLD", 0.05) == (1.0, 0.75) and G.decide("S_signal_score", "SELL", -0.2) == (0.0, 0.0)


def _by(rows):
    return {(r["strategy"], r["book"]): r for r in rows}


def test_all_in_all_out_in_each_book_and_hold_keeps():
    states = {}
    rows = _by(G.step_hour(states, T0, "BUY", 0.2, 60000.0, (599000.0, 607000.0)))
    m, f, n = rows[("S_signal_all", "modell")], rows[("S_signal_all", "firi")], rows[("S_signal_all", "nullkost")]
    assert m["action"] == f["action"] == n["action"] == "BUY" and m["reason"] == "signal"
    assert m["btc"] == pytest.approx(500 * (1 - 0.0125) / 60000) and m["fee"] == pytest.approx(500 * 0.0125)
    assert f["btc"] == pytest.approx(500 * (1 - 0.007) / 607000) and f["price_buy"] == 607000 and f["price_mark"] == 599000
    assert n["btc"] == pytest.approx(500 / 60000) and n["fee"] == 0
    states = {k: engine.State(**r["state"]) for k, r in rows.items()}
    held = _by(G.step_hour(states, T0 + H, "HOLD", 0.0, 61000.0, (609000.0, 617000.0)))[("S_signal_all", "modell")]
    assert held["action"] == "NONE" and held["reason"] is None and held["value"] == pytest.approx(m["btc"] * 61000)
    states = {k: engine.State(**r["state"]) for k, r in rows.items()}
    sold = _by(G.step_hour(states, T0 + H, "SELL", -0.2, 59000.0, (589000.0, 597000.0)))
    fs = sold[("S_signal_all", "firi")]
    assert fs["action"] == "SELL" and fs["btc"] == 0 and fs["cash"] == pytest.approx(f["btc"] * 589000 * (1 - 0.007))


def test_the_strength_account_steps_by_quarters_and_the_firi_book_stands_still_without_a_quote():
    rows = _by(G.step_hour({}, T0, "HOLD", 0.0, 60000.0, None))
    assert ("S_signal_score", "firi") not in rows and ("S_signal_all", "firi") not in rows  # no quote: no Firi decision
    s = rows[("S_signal_score", "modell")]
    assert s["target"] == 0.5 and s["btc"] * 60000 == pytest.approx(250 * (1 - 0.0125))  # half in at score 0
    states = {k: engine.State(**r["state"]) for k, r in rows.items()}
    up = _by(G.step_hour(states, T0 + H, "BUY", 0.2, 60000.0, None))[("S_signal_score", "nullkost")]
    assert up["target"] == 1.0 and up["action"] == "BUY" and up["cash"] == pytest.approx(0.0)


def test_only_hours_within_two_hours_of_their_cutoff_are_decided_and_never_twice():
    preds = [(T0 + k * H, "BUY", 0.2, 60000.0) for k in range(5)]
    now = T0 + 5 * H + timedelta(minutes=12)          # the run for the 14:00 hour (cutoff 15:00)
    due = G.due_hours(preds, set(), now)
    assert [p[0] for p in due] == [T0 + 3 * H, T0 + 4 * H]  # 12:00 (cutoff 13:00) is 2 h 12 min old: too late
    assert [p[0] for p in G.due_hours(preds, {T0 + 3 * H}, now)] == [T0 + 4 * H]
    assert G.due_hours([(now, "BUY", 0.2, 1.0)], set(), now) == []  # its cutoff is still in the future


def test_the_page_document_shows_the_hourly_accounts_with_buy_and_hold_and_no_cost():
    rows = []
    states = {}
    for k, (sig, score, close) in enumerate([("BUY", 0.2, 100.0), ("HOLD", 0.0, 110.0), ("SELL", -0.2, 105.0)]):
        out = G.step_hour(states, T0 + k * H, sig, score, close, (close * 9.9, close * 10.1))
        for r in out:
            states[(r["strategy"], r["book"])] = engine.State(**r["state"])
        rows += out
    days = [{"day": date(2030, 1, 1), "close": 105.0, "firi_bid": 1039.5, "firi_ask": 1060.5}]
    doc = P.build_document(days, [], [], [], [], datetime(2030, 1, 1, 14, tzinfo=UTC), first_day=date(2030, 1, 1),
                           signal_rows=rows)
    acc = {a["id"]: a for a in doc["books"]["modell"]["accounts"]}
    a = acc["S_signal_all"]
    assert a["hourly"] and a["family"] == "S" and a["trades"] == 2 and not a["in_btc"]
    assert a["value"] == pytest.approx(round(500 * (1 - 0.0125) / 100 * 105 * (1 - 0.0125), 2))
    assert a["nocost"]["value"] == pytest.approx(525.0) and a["buy_hold_same_period"] == pytest.approx((1 - 0.0125) * 1.05 - 1, abs=1e-5)
    assert a["hourly_series"]["t"][0] == (T0 + H).isoformat() and len(a["hourly_series"]["v"]) == 3
    assert a["values"] == [a["value"]] and [e["action"] for e in a["events"]] == ["BUY", "SELL"]
    assert {x["id"] for x in doc["books"]["firi"]["accounts"]} == {"S_signal_all", "S_signal_score"}
    assert doc["books"]["modell"]["summary"]["accounts"] == 2  # the no-cost reference is never an account of its own


def test_the_page_and_the_engine_use_the_same_costs_and_the_job_never_fails(monkeypatch):
    assert P.SIGNAL_COSTS == G.COSTS
    for name in ("record_market", "run_once", "publish_snapshot"):
        monkeypatch.setattr(R, name, lambda: "ok")
    monkeypatch.setattr(G, "run_signal", lambda: (_ for _ in ()).throw(RuntimeError("database down")))
    monkeypatch.setattr(R, "record_error", lambda *a, **k: None)
    assert R.main([]) == 0


# ---------------------------------------------------------------- the review's findings (2026-12-02), each pinned

def test_an_hour_before_one_already_decided_is_never_decided_later():
    preds = [(T0 + k * H, "BUY", 0.2, 60000.0) for k in range(3)]
    now = T0 + 3 * H + timedelta(minutes=12)
    assert [p[0] for p in G.due_hours(preds, {T0 + 2 * H}, now)] == []  # 10:00 and 11:00 come before the decided 12:00


def test_the_firi_price_time_is_stored_and_never_before_the_cutoff():
    fetched = T0 + H + timedelta(minutes=13)
    rows = _by(G.step_hour({}, T0, "BUY", 0.2, 60000.0, (599000.0, 607000.0, fetched)))
    assert rows[("S_signal_all", "firi")]["price_at"] == fetched
    assert rows[("S_signal_all", "modell")]["price_at"] == T0 + H == rows[("S_signal_all", "nullkost")]["price_at"]


def _doc_with(signal_rows, now, bh_ret_rows=True):
    days = [{"day": date(2030, 1, 1), "close": 100.0, "firi_bid": 990.0, "firi_ask": 1010.0},
            {"day": date(2030, 1, 2), "close": 92.0, "firi_bid": 910.8, "firi_ask": 929.2}]
    ledger = []
    if bh_ret_rows:
        for d, v in ((date(2030, 1, 1), 493.75), (date(2030, 1, 2), 454.25)):  # buy-and-hold since day 1: about -9 %
            ledger.append({"day": d, "strategy": "BASE_buy_and_hold", "book": "modell", "active": True,
                           "action": "BUY" if d.day == 1 else "NONE", "notional": 500.0 if d.day == 1 else 0.0,
                           "fee": 6.25 if d.day == 1 else 0.0, "cash": 0.0, "btc": 4.9375, "value": v, "reason": None})
    return P.build_document(days, ledger, [], [], [], now, first_day=date(2030, 1, 1), signal_rows=signal_rows)


def test_the_hourly_accounts_are_never_ranked_against_buy_and_hold_from_an_earlier_start():
    start = datetime(2030, 1, 2, 0, tzinfo=UTC)
    rows = G.step_hour({}, start, "SELL", -0.2, 92.0, None)  # in cash at 0 % while buy-and-hold since day 1 is about -9 %
    s = _doc_with(rows, start + 3 * H)["books"]["modell"]["summary"]
    assert "S_signal_all" not in s["best"] + s["worst"] and s["beat_buy_hold"] == 0 and s["ranked"] == 0
    assert s["accounts"] == 3 and s["flat"] == 2  # still counted as accounts, just never ranked across periods


def test_every_trade_is_counted_even_when_the_list_is_cut_and_today_is_not_a_whole_day():
    states, rows = {}, []
    for k in range(P.EVENTS_SHOWN + 40):
        sig = "BUY" if k % 2 == 0 else "SELL"
        out = G.step_hour(states, T0 + k * H, sig, 0.2 if sig == "BUY" else -0.2, 100.0, None)
        for r in out:
            states[(r["strategy"], r["book"])] = engine.State(**r["state"])
        rows += out
    now = T0 + (P.EVENTS_SHOWN + 41) * H
    a = {x["id"]: x for x in _doc_with(rows, now, bh_ret_rows=False)["books"]["modell"]["accounts"]}["S_signal_all"]
    assert a["trades"] == P.EVENTS_SHOWN + 40 and len(a["events"]) == P.EVENTS_SHOWN
    assert a["first_hour"] == (T0 + H).isoformat()  # the first decision, at the cutoff
    days_seen = {(T0 + k * H).date() for k in range(P.EVENTS_SHOWN + 40)}
    assert a["no_loss_5"]["n"] == len(days_seen - {now.date()}) + 1 - 5  # today's unfinished day is left out
