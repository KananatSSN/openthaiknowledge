"""ข้อ 23 — a = 5 − x − 3/x goes down from 3/2 to 1 for x from 2 to 3, so A = (1, 3/2); B is b < 7/5 or b > 5/3: (1, 1.4).

``c`` is the 3 of ax − 3. The answer is the two ends. ``check`` counts the roots for many a and sharpens the ends by bisection."""
from fractions import Fraction

PARAMS = {'c': 3}
ANSWER = (1, Fraction(7, 5))
TOL = 1e-5
VARIANTS = [{'c': 2.4}, {'c': 2.7}, {'c': 4.5}]


def solve(c):
    low, high = c / 3, c / 2
    out = [(p, q) for p, q in ((low, min(high, 1.4)), (max(low, 5 / 3), high)) if p < q]
    assert len(out) == 1
    return out[0]


def check(c):
    X = [2 + 1e-7 + (1 - 2e-7) * k / 300 for k in range(301)]

    def member(a):
        g = [a * x - c - (3 - x) * (x - 2) for x in X]
        return sum(p * q < 0 for p, q in zip(g, g[1:])) == 1 and abs(a - 1) < abs(6 - 4 * a)
    A = [0.10037 + k / 50 for k in range(150)]
    out = []
    for p, q in zip(A, A[1:]):
        if member(p) != member(q):
            side = member(p)
            for _ in range(40):
                m = (p + q) / 2
                p, q = (m, q) if member(m) == side else (p, m)
            out.append(p)
    return tuple(out)
