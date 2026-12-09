"""ข้อ 2 — ((p → q) ∧ r) → ((p → r) ∧ q) is false only when r is true and q false, and then p → q forces p false; so (p ∧ q) ∨ r is
the true option (2).

The answer is the true option (a tuple if several). ``flip`` negates p, q, r inside the given statement (the paper: none). ``solve``
uses Python's logic; ``check`` the 0/1 arithmetic (and = min, or = max, not = 1 − x)."""

PARAMS = {'flip': (False, False, False)}
ANSWER = 2
VARIANTS = [{'flip': (True, False, False)}, {'flip': (False, True, False)}, {'flip': (False, False, True)}]


def solve(flip=(False, False, False)):
    from itertools import product
    imp = lambda a, b: (not a) or b
    opts = [lambda p, q, r: (p or q) and r, lambda p, q, r: (p and q) or r, lambda p, q, r: p or (q and r),
            lambda p, q, r: p and (q or r)]
    rows = []
    for p, q, r in product((False, True), repeat=3):
        P, Q, R = p ^ flip[0], q ^ flip[1], r ^ flip[2]
        if not imp(imp(P, Q) and R, imp(P, R) and Q):
            rows.append((p, q, r))
    good = [i + 1 for i, f in enumerate(opts) if rows and all(f(*v) for v in rows)]
    return (good[0] if len(good) == 1 else tuple(good)) if good else 5


def check(flip=(False, False, False)):
    from itertools import product
    imp = lambda a, b: max(1 - a, b)
    opts = [lambda p, q, r: min(max(p, q), r), lambda p, q, r: max(min(p, q), r), lambda p, q, r: max(p, min(q, r)),
            lambda p, q, r: min(p, max(q, r))]
    rows = []
    for p, q, r in product((0, 1), repeat=3):
        P, Q, R = (p + flip[0]) % 2, (q + flip[1]) % 2, (r + flip[2]) % 2
        if imp(min(imp(P, Q), R), min(imp(P, R), Q)) == 0:
            rows.append((p, q, r))
    good = [i + 1 for i, f in enumerate(opts) if rows and min(f(*v) for v in rows) == 1]
    return (good[0] if len(good) == 1 else tuple(good)) if good else 5
