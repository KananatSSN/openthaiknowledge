"""ข้อ 20 — n⁴ + 4n² + 16 = (n² − 2n + 4)(n² + 2n + 4) and n² + 2n + 4 = h(n + 2) with h(m) = m² − 2m + 4, so the quotient
telescopes to h(22)/h(2) = 444/4 = 111.

The answer is the value. ``check`` multiplies the factors exactly."""

from fractions import Fraction

PARAMS = {'top': (4, 8, 12, 16, 20), 'bottom': (2, 6, 10, 14, 18)}
ANSWER = 111
VARIANTS = [{'top': (4, 8, 12), 'bottom': (2, 6, 10)}, {'top': (4,), 'bottom': (2,)}, {'top': (4, 8, 12, 16, 20, 24), 'bottom': (2, 6, 10, 14, 18, 22)}]


def solve(top=(4, 8, 12, 16, 20), bottom=(2, 6, 10, 14, 18)):
    h = lambda m: m * m - 2 * m + 4
    assert all(t - b == 2 for t, b in zip(top, bottom))
    v = Fraction(h(top[-1] + 2), h(bottom[0]))
    return int(v) if v.denominator == 1 else float(v)


def check(top=(4, 8, 12, 16, 20), bottom=(2, 6, 10, 14, 18)):
    f = lambda n: n ** 4 + 4 * n * n + 16
    num = den = 1
    for t in top:
        num *= f(t)
    for b in bottom:
        den *= f(b)
    v = Fraction(num, den)
    return int(v) if v.denominator == 1 else float(v)
