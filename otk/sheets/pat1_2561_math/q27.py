"""ข้อ 27 — g(y) = g⁻¹(y) only at y = −1, and f(a) = −1 gives a = 0; f(−5/6) + f(5) = −1/11 + 3/2 = 31/22.

g(x) = mx + c. ``check`` finds a by scanning g(f(a)) − g⁻¹(f(a)) for a sign change and bisecting."""
from fractions import Fraction

PARAMS = {'m': 6, 'c': 5}
ANSWER = Fraction(31, 22)
TOL = 1e-7
VARIANTS = [{'m': 3, 'c': 4}, {'m': 2, 'c': 5}, {'m': 4, 'c': 9}]


def solve(m, c):
    f = lambda x: Fraction(x + 1) / (x - 1)
    y = Fraction(-c, m - 1)
    a = f(y)                                            # f is its own inverse
    return f(Fraction(a - c) / m) + f(m * a + c)


def check(m, c):
    f = lambda x: (x + 1) / (x - 1)
    h = lambda x: (m * f(x) + c) - (f(x) - c) / m
    xs = [-20 + i / 37 + 0.0011 for i in range(1500)]
    roots = []
    for p, q in zip(xs, xs[1:]):
        if (p - 1) * (q - 1) > 0 and h(p) * h(q) < 0:
            for _ in range(80):
                mid = (p + q) / 2
                p, q = (mid, q) if h(mid) * h(p) > 0 else (p, mid)
            roots.append(p)
    assert len(roots) == 1
    a = roots[0]
    return f((a - c) / m) + f(m * a + c)
