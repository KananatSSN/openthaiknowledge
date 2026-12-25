"""ข้อ 1 — r and s are false and p ∨ q is true; p ⇔ r makes p false, so q is true. Only choice 2 is true.

``same`` is the value of p ⇔ r, and ``join`` the word between p and q. The answer lists the choices true in every case left.
``check`` works with 0 and 1."""
from itertools import product

PARAMS = {'same': True, 'join': 'or'}
ANSWER = (2,)
VARIANTS = [{'same': False}, {'same': False, 'join': 'and'}, {'join': 'xor'}]


def solve(same, join):
    imp = lambda u, v: not u or v
    r = s = False
    p = not same
    cases = [(p, q) for q in (True, False) if {'or': p or q, 'and': p and q, 'xor': p != q}[join]]
    assert cases
    f = (lambda p, q: imp(q, p) and imp(q, r), lambda p, q: imp(q, p or (q and not r)), lambda p, q: imp(p, s) == (r == q),
         lambda p, q: (r == s) and imp(q, p and r))
    return tuple(i for i, g in enumerate(f, 1) if all(g(*c) for c in cases))


def check(same, join):
    good = [1] * 4
    for p, q, r, s in product((0, 1), repeat=4):
        first = {'or': max(p, q), 'and': p * q, 'xor': abs(p - q)}[join]
        if first <= max(r, s) or (p == r) != same:
            continue
        rows = (min(q <= p, q <= r), q <= max(p, min(q, 1 - r)), (p <= s) == (r == q), min(r == s, q <= min(p, r)))
        good = [g * v for g, v in zip(good, rows)]
    return tuple(i for i, g in enumerate(good, 1) if g)
