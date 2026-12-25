"""ข้อ 1 — p and r are true and q is free. Choice 3 is ∼q ⇔ q, always false. 1 and 2 are always true, 4 has the value of q.

``p`` and ``q`` are the values (None: free). The answer lists the choices false in every case left. ``check`` works with 0 and 1."""
from itertools import product

PARAMS = {'p': True, 'q': None}
ANSWER = (3,)
VARIANTS = [{'q': True}, {'q': False}, {'p': False}]


def solve(p, q):
    imp = lambda u, v: not u or v
    cases = [(b, c) for b in ((True, False) if q is None else (q,)) for c in (True, False) if imp(p, imp(b, c)) and (c or not p)]
    f = (lambda b, c: imp(p, imp(b, not c)) == (not (b and c)), lambda b, c: imp(p, imp(c, b)) == imp(imp(c, p), b),
         lambda b, c: imp(p, not (c and b)) == imp(c, p and b), lambda b, c: (p or not imp(b, c)) == imp(c, imp(p, b)))
    return tuple(i for i, g in enumerate(f, 1) if not any(g(b, c) for b, c in cases))


def check(p, q):
    hits = [0] * 4
    for a, b, c in product((0, 1), repeat=3):
        if a != p or (q is not None and b != q) or a * b > c or a > c:
            continue
        hits[0] += (a * b * c == 0) == (b * c == 0)
        hits[1] += (a * c <= b) == ((c <= a) <= b)
        hits[2] += (a * b * c == 0) == (c <= a * b)
        hits[3] += (max(a, b * (1 - c)) == 1) == (a * c <= b)
    return tuple(i for i, h in enumerate(hits, 1) if h == 0)
