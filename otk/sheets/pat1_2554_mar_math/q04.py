"""ข้อ 4 — the product of the three sums is xyz + 1/(xyz) + the three sums: 32·81·w = 2½ + 32 + 81 + w, w = 231/5182 and 5182 − 231 = 4951.

``m``, ``s`` and ``t`` are the 2, 32 and 81. ``check`` finds x, y and z."""
from fractions import Fraction

PARAMS = {'m': 2, 's': 32, 't': 81}
ANSWER = 4951
VARIANTS = [{'m': 1}, {'s': 5, 't': 7}, {'m': 3}]


def solve(m, s, t):
    w = (m + Fraction(1, m) + s + t) / (s * t - 1)
    return abs(w.numerator - w.denominator)


def check(m, s, t):
    # u = 1/z: x = s − u, y = mu/x and y + 1/x = t
    u = Fraction(s * t - 1, m + t)
    x = s - u
    y = m * u / x
    assert x > 0 and x * y / u == m and x + u == s and y + 1 / x == t
    w = 1 / u + 1 / y
    return abs(w.numerator - w.denominator)
