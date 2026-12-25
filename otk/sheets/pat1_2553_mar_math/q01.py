"""ข้อ 1 — ∼p ⇒ q is p ∨ q, and ∼p ∧ ∼q is its opposite, so choice 4 is always false. The others are tautologies.

``end`` is the right side of choice 4. The answer lists the choices that are false in every row. ``check`` works with 0 and 1."""
from itertools import product

PARAMS = {'end': 'neither'}
ANSWER = (4,)
VARIANTS = [{'end': 'or'}, {'end': 'and'}, {'end': 'p'}]


def solve(end):
    right = {'neither': lambda p, q: not p and not q, 'or': lambda p, q: p or q, 'and': lambda p, q: p and q, 'p': lambda p, q: p}[end]
    imp = lambda u, v: not u or v
    rows = list(product((True, False), repeat=2))
    choices = (lambda p, q: imp(p, q) or p, lambda p, q: imp(not p and p, q), lambda p, q: imp(imp(p, q) and p, q),
               lambda p, q: imp(not p, q) == bool(right(p, q)))
    return tuple(i for i, f in enumerate(choices, 1) if not any(f(p, q) for p, q in rows))


def check(end):
    out = []
    totals = [0] * 4
    for p in (0, 1):
        for q in (0, 1):
            either = p + q - p * q
            r = {'neither': 1 - either, 'or': either, 'and': p * q, 'p': p}[end]
            pq = 1 - p * (1 - q)
            totals[0] += max(pq, p)
            totals[1] += 1 - (1 - p) * p * (1 - q)
            totals[2] += 1 - pq * p * (1 - q)
            totals[3] += 1 - abs(either - r)
    for i, t in enumerate(totals, 1):
        if t == 0:
            out.append(i)
    return tuple(out)
