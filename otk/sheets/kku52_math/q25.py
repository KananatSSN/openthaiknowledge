"""ข้อ 25 — (p ∨ q) → r false makes r false and p ∨ q true; then p ∧ r is false, so q ↔ T forces q true. Over the remaining cases
(p either way) only r ∨ q is always true (option 4).

The answer is the option true in every case allowed. ``v`` are the given truth values of the two statements. ``solve`` uses Python's
logic; ``check`` uses 0/1 arithmetic.
"""

from itertools import product

PARAMS = {"v": (False, True)}
ANSWER = 4
VARIANTS = [{"v": (True, True)}, {"v": (False, False)}, {"v": (True, False)}]


def _pick(cases, opts):
    if not cases:
        return None
    hits = [k for k, f in opts.items() if all(f(*c) for c in cases)]
    return hits[0] if len(hits) == 1 else (tuple(hits) if hits else None)


def solve(v=(False, True)):
    cases = [(p, q, r) for p, q, r in product((False, True), repeat=3)
             if ((not (p or q)) or r) == v[0] and (q == (not (p and r))) == v[1]]
    return _pick(cases, {1: lambda p, q, r: p and r, 2: lambda p, q, r: p and q, 3: lambda p, q, r: r and q, 4: lambda p, q, r: r or q})


def check(v=(False, True)):
    imp = lambda a, b: max(1 - a, b)
    iff = lambda a, b: 1 - abs(a - b)
    cases = [(p, q, r) for p, q, r in product((0, 1), repeat=3)
             if imp(max(p, q), r) == int(v[0]) and iff(q, 1 - min(p, r)) == int(v[1])]
    return _pick(cases, {1: lambda p, q, r: min(p, r), 2: lambda p, q, r: min(p, q), 3: lambda p, q, r: min(r, q), 4: lambda p, q, r: max(r, q)})
