"""ข้อ 11 — f(x) = 2F′(2x), so f(1) = −10 and f′(−1) = 4F″(−2) = −16: f(x) = 2(x − 3)² − 18, and the area is 36.

``p`` and ``q`` are the −5 and −4. ``check`` finds the coefficients of F and adds |f| with Simpson's rule."""
from fractions import Fraction

PARAMS = {'p': -5, 'q': -4}
ANSWER = 36
VARIANTS = [{'p': -10}, {'q': -2}, {'p': -20, 'q': -6}]


def solve(p, q):
    a = Fraction(4 * q, -8)
    c = 2 * p - 4 * a
    assert 9 * a + c <= 0                                 # f stays below the X axis from 0 to 3
    return -(9 * a + 3 * c)


def check(p, q):
    # F′(t) = 3At² + 2Bt + C with F″(6) = 0 (x = 3), F″(−2) = q and F′(2) = p
    A = Fraction(-q, 48)
    B = -18 * A
    C = p - 12 * A - 4 * B
    f = lambda x: 2 * (3 * A * (2 * x) ** 2 + 2 * B * 2 * x + C)
    return sum((abs(f(x)) + 4 * abs(f(x + Fraction(1, 8))) + abs(f(x + Fraction(1, 4)))) / 24 for x in (Fraction(k, 4) for k in range(12)))
