"""ข้อ 36 — the numbers 1, 6, 15, 28 are n(2n − 1), and with r = 1/(1 + x) the sum is (1 + 3r)/(1 − r)³ = (x + 4)(x + 1)²/x³ = 27/4: x = 2.

``total`` is the 27/4. ``check`` adds the series and finds x by bisection."""
from fractions import Fraction

PARAMS = {'total': Fraction(27, 4)}
ANSWER = 2
TOL = 1e-7
VARIANTS = [{'total': 20}, {'total': Fraction(112, 27)}, {'total': Fraction(25, 8)}]


def solve(total):
    # the sum falls as x grows, so at most one x fits
    return next(Fraction(k, 6) for k in range(1, 600)
                if (Fraction(k, 6) + 4) * (Fraction(k, 6) + 1) ** 2 == total * Fraction(k, 6) ** 3)


def check(total):
    def series(x):
        r, value, power = 1 / (1 + x), 0.0, 1.0
        for n in range(1, 400):
            value += n * (2 * n - 1) * power
            power *= r
        return value
    lo, hi = 0.3, 50.0
    for _ in range(60):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if series(x) > total else (lo, x)
    return lo
