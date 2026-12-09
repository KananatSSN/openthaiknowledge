"""ข้อ 3 — f(x/3 + 2) = 2x − 1 gives f(t) = 6t − 13, so f(1) = −7; f(g(x)) = 12x + 5 gives g(x) = 2x + 3, and g(−7) = −11.

The answer is g(f(1)). ``solve`` writes f and g out; ``check`` inverts each rule at the one point it needs."""

from fractions import Fraction

PARAMS = {'inner': (3, 2), 'outer': (2, -1), 'fg': (12, 5), 'at': 1}
ANSWER = -11
VARIANTS = [{'fg': (6, 1)}, {'at': 4}, {'inner': (2, 1), 'outer': (4, 3)}]


def solve(inner=(3, 2), outer=(2, -1), fg=(12, 5), at=1):
    p, q = inner
    a, b = outer
    m = Fraction(a * p)                         # f(t) = m t + k
    k = b - a * p * q
    f1 = m * at + k
    g = lambda x: (fg[0] * x + fg[1] - k) / m
    v = g(f1)
    return int(v) if v.denominator == 1 else float(v)


def check(inner=(3, 2), outer=(2, -1), fg=(12, 5), at=1):
    p, q = inner
    a, b = outer
    u = (at - q) * p                           # f(u/p + q) = a u + b at u/p + q = at
    f1 = a * u + b
    u2 = Fraction(fg[0] * f1 + fg[1] - b, a)       # g(f1) = u2/p + q with f(u2/p + q) = fg(f1)
    v = u2 / p + q
    return int(v) if v.denominator == 1 else float(v)
