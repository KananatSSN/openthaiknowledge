"""ข้อ 28 — f = x⁴ + 3x³ and g = x³ + 3x²; the quotient rule at −2 uses g(−1) = 2 and g′(−1) = −3.

``check`` takes an exact small difference quotient."""
from fractions import Fraction as F

PARAMS = {'p': 4, 'q': 9, 'x': -2}
ANSWER = -4
TOL = 1e-6
VARIANTS = [{'x': 1}, {'q': 6, 'x': 2}]


def solve(p=4, q=9, x=-2):
    a, b = F(p, 4), F(q, 3)
    f, df = a * x ** 4 + b * x ** 3, p * x ** 3 + q * x * x
    g, dg = a * (x + 1) ** 3 + b * (x + 1) ** 2, 3 * a * (x + 1) ** 2 + 2 * b * (x + 1)
    return (df * g - f * dg) / (g * g)


def check(p=4, q=9, x=-2):
    def f(t):                           # f added up from f(0) = 0 by Simpson, exact for a cubic
        return t / 6 * sum(w * (p * u ** 3 + q * u * u) for w, u in ((1, 0), (4, t / 2), (1, t)))

    def ratio(t):
        return f(t) / (f(t + 1) / (t + 1))
    h = F(1, 10 ** 6)
    return float((ratio(x + h) - ratio(x - h)) / (2 * h))
