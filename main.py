"""Deterministic small-tape sniper for the Dec 16 pump.fun 6H paper sprint.

Pure function of the replay batches: no clock, no randomness, no network.
Skip the create slot, let a launch settle a few slots, then buy once and
small only on a clean tape; exit whole on take-profit, stop-loss, a time
stop, or a creator sell.
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "vendor"))
import makefun_bot

SOL = makefun_bot.LAMPORTS_PER_SOL

# --- entry filters (tuned by measured grade-local grid, see STATUS.md) ---
MIN_AGE_SLOTS = 7
MAX_AGE_SLOTS = 90
WANTED_OUTSIDE_BUYERS = 2
MAX_CREATOR_BUY = 1 * SOL
MAX_SINGLE_SELL_BPS = 2000          # no single sell over 20% of reserves
MAX_RUNUP_X100 = 300                # price at most 3.00x the create price
MIN_REAL_RESERVE = 10 * SOL // 10   # 1.0 SOL
MAX_REAL_RESERVE = 30 * SOL

# --- sizing ---
STAKE = SOL // 10                   # 0.1 SOL per coin, before the size cap
MIN_STAKE = SOL // 100              # never bother below 0.01 SOL

# --- exits ---
TAKE_PROFIT_BPS = 800               # +8%
STOP_LOSS_BPS = 400                 # -4%
TIME_STOP_SLOTS = 12

SLIPPAGE_BPS = 500


class Tape:
    """What the replay has shown about one mint so far."""

    __slots__ = (
        "created_slot", "creator", "create_price_num", "create_price_den",
        "outside_buyers", "net_flow", "creator_buy", "creator_sold",
        "worst_sell_bps", "bought", "buy_slot", "sell_sent",
    )

    def __init__(self, slot, creator, vq, vt):
        self.created_slot = slot
        self.creator = creator
        self.create_price_num = vq
        self.create_price_den = vt
        self.outside_buyers = set()
        self.net_flow = 0
        self.creator_buy = 0
        self.creator_sold = False
        self.worst_sell_bps = 0
        self.bought = False
        self.buy_slot = None
        self.sell_sent = False


tapes = {}


def _price_ok(curve, tape):
    """Runup guard: current virtual price <= MAX_RUNUP of the create price."""
    if tape.create_price_den <= 0 or curve.virtual_token_reserves <= 0:
        return False
    # vq/vt <= (MAX_RUNUP_X100/100) * create_vq/create_vt, cross-multiplied
    left = curve.virtual_quote_reserves * tape.create_price_den * 100
    right = MAX_RUNUP_X100 * tape.create_price_num * curve.virtual_token_reserves
    return left <= right


def _clean_tape(tape):
    return (
        len(tape.outside_buyers) == WANTED_OUTSIDE_BUYERS
        and tape.net_flow >= 0
        and not tape.creator_sold
        and tape.creator_buy <= MAX_CREATOR_BUY
        and tape.worst_sell_bps <= MAX_SINGLE_SELL_BPS
    )


def _observe(batch):
    for e in batch["events"]:
        kind = e["event"]
        mint = e["mint"]
        if kind == "CreateEvent":
            tapes[mint] = Tape(
                e["slot"], e.get("creator") or e.get("user"),
                int(e["virtual_quote_reserves"]), int(e["virtual_token_reserves"]),
            )
        elif kind == "TradeEvent":
            tape = tapes.get(mint)
            if tape is None:
                continue
            amount = int(e["sol_amount"])
            user = e["user"]
            if e["is_buy"]:
                tape.net_flow += amount
                if user == tape.creator:
                    tape.creator_buy += amount
                else:
                    tape.outside_buyers.add(user)
            else:
                tape.net_flow -= amount
                if user == tape.creator:
                    tape.creator_sold = True
                real = int(e["real_quote_reserves"])
                if real > 0:
                    bps = amount * 10000 // real
                    if bps > tape.worst_sell_bps:
                        tape.worst_sell_bps = bps


def _exits(state, orders, budget):
    for mint in sorted(state.positions):
        if len(orders) >= budget:
            break
        tape = tapes.get(mint)
        if tape is None or tape.sell_sent:
            continue
        holding = state.positions[mint]
        curve = state.curves.get(mint)
        if curve is None or curve.virtual_token_reserves <= 0 or holding.token_amount <= 0:
            continue
        # value ratio vs cost: (vq/vt) / (cost/tokens), in bps of cost
        value_bps = (
            curve.virtual_quote_reserves * holding.token_amount * 10000
            // (curve.virtual_token_reserves * max(holding.cost_lamports, 1))
        )
        held_slots = state.slot - tape.buy_slot if tape.buy_slot is not None else 0
        if (
            value_bps >= 10000 + TAKE_PROFIT_BPS
            or value_bps <= 10000 - STOP_LOSS_BPS
            or held_slots >= TIME_STOP_SLOTS
            or tape.creator_sold
        ):
            tape.sell_sent = True
            orders.append({
                "side": "sell", "mint": mint,
                "token_amount": holding.token_amount,
                "max_slippage_bps": SLIPPAGE_BPS,
            })


def _entries(state, orders, budget):
    caps = state.hello["caps"]
    committed = state.committed_position_count()
    free_cash = state.free_cash_lamports()
    for mint in sorted(tapes):
        if len(orders) >= budget or committed >= caps["max_open_positions"]:
            break
        tape = tapes[mint]
        if tape.bought or tape.created_slot is None:
            continue
        age = state.slot - tape.created_slot
        if age < MIN_AGE_SLOTS or age > MAX_AGE_SLOTS:
            continue
        if not _clean_tape(tape):
            continue
        curve = state.curves.get(mint)
        if curve is None or curve.complete:
            continue
        real = curve.real_quote_reserves
        if real < MIN_REAL_RESERVE or real > MAX_REAL_RESERVE:
            continue
        if not _price_ok(curve, tape):
            continue
        stake = min(STAKE, state.max_buy_lamports(mint), free_cash)
        if stake < MIN_STAKE:
            continue
        tape.bought = True
        tape.buy_slot = state.slot
        committed += 1
        free_cash -= stake
        orders.append({
            "side": "buy", "mint": mint,
            "quote_lamports": stake,
            "max_slippage_bps": SLIPPAGE_BPS,
        })


def on_batch(state, batch):
    _observe(batch)
    budget = state.hello["caps"]["max_orders_per_batch"]
    orders = []
    _exits(state, orders, budget)
    _entries(state, orders, budget)
    # forget stale mints we never bought so the map stays small
    stale = [
        m for m, t in tapes.items()
        if not t.bought and t.created_slot is not None
        and state.slot - t.created_slot > MAX_AGE_SLOTS
    ]
    for m in stale:
        del tapes[m]
    return orders


if __name__ == "__main__":
    makefun_bot.run(on_batch)
