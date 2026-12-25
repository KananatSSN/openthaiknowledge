"""ข้อ 2 — P(x) is true and Q(x) false for every x. Then P(x) → Q(x) is always false: choice 1.

``P`` and ``Q`` are the values the two hold for every x. The answer lists the false choices. ``check`` builds small universes."""
PARAMS = {'P': True, 'Q': False}
ANSWER = (1,)
VARIANTS = [{'Q': True}, {'P': False}, {'P': False, 'Q': True}]


def solve(P, Q):
    # with one value for every x, ∀ and ∃ say the same
    values = ((not P) or Q, (not P) or (not Q), P and not Q, (not P) or (not Q))
    return tuple(i for i, v in enumerate(values, 1) if not v)


def check(P, Q):
    out = set()
    for size in (1, 2, 5):
        U = range(size)
        hold_p, hold_q = (set(U) if P else set()), (set(U) if Q else set())
        rows = (hold_p <= hold_q, any(x not in hold_p or x not in hold_q for x in U), bool(hold_p - hold_q),
                not hold_p & hold_q)
        out.add(tuple(i for i, v in enumerate(rows, 1) if not v))
    return out.pop() if len(out) == 1 else None
