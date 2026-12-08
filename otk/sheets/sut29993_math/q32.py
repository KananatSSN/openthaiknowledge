"""ข้อ 32–33 — ค่าสุดขีดสัมพัทธ์: f′ changes sign only at 0 (from + to −): a maximum f(0) = −p/q² = −1/4, no minimum.

The answer is (minima, maxima) as (x, value) pairs: ((), ((0, −1/4),)). ``check`` scans the sign of f′.
"""

from ._curve import f, grid, slope

PARAMS = {"p": 1.0, "q": 2.0}
ANSWER = ((), ((0.0, -0.25),))
VARIANTS = [{"p": 3.0}, {"q": 1.0}, {"p": -2.0, "q": 3.0}]
TOL = 1e-6


def solve(p=1.0, q=2.0):
    return ((), ((0.0, -p / (q * q)),))


def check(p=1.0, q=2.0):
    xs = grid(q, n=4001)
    minima, maxima = [], []
    for x1, x2 in zip(xs, xs[1:]):
        if x1 < -q < x2 or x1 < q < x2:
            continue  # across an asymptote
        s1, s2 = slope(p, q, x1), slope(p, q, x2)
        if s1 > 0 >= s2 or s1 >= 0 > s2:
            x = (x1 + x2) / 2
            maxima.append((round(x, 6) + 0.0, f(p, q, x)))
        elif s1 < 0 <= s2 or s1 <= 0 < s2:
            x = (x1 + x2) / 2
            minima.append((round(x, 6) + 0.0, f(p, q, x)))
    return (tuple(minima), tuple(maxima))
