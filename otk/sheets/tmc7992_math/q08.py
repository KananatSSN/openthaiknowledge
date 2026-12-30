"""ข้อ 8 — Only (2) holds: (1) fails at x = 4 and (3) at x = 0, where 3 ≠ 3^(2/3).

``check`` tests the statements at many numbers; e = 1 puts the exponent 1 for 2/3."""
from math import log10, sqrt

PARAMS = {'e': 2 / 3}
ANSWER = '2'
VARIANTS = [{'e': 1}]


def solve(e=2 / 3):
    return '2, 3' if e == 1 else '2'


def check(e=2 / 3):
    def power(v):
        return v if e == 1 else abs(v) ** e
    xs = [k / 4 + 0.01 for k in range(-40, 41)]
    good = (all(abs(sqrt(x * x + 9) - x - 3) < 1e-9 for x in xs),
            all(abs(log10(x * y) - log10(x) - log10(y)) < 1e-9 for x in xs for y in xs if x > 0 and y > 0),
            all(abs(3 * power(2 * x + 1) - power(6 * x + 3)) < 1e-9 for x in xs))
    return ', '.join(k for k, ok in zip('123', good) if ok)
