"""ข้อ 40 — f(x) = x² + 1/x + C with f(1) = 1, so C = −1 and g(x) = x⁴ + x + 1/x − 1. x³g″(x) = 12x⁵ + 2 and the integral is
126 + 6 = 132.

f′(x) = (kx⁴ − x)/x³ and g(1) = ``g1``. ``check`` integrates by parts twice: [x³g′ − 3x²g] + 6∫xg."""
from fractions import Fraction

PARAMS = {'k': 2, 'g1': 2, 'lo': -1, 'hi': 2}
ANSWER = 132
VARIANTS = [{'g1': 6}, {'k': 4}, {'lo': 1, 'hi': 3}]


def solve(k, g1, lo, hi):
    # x³g″ = 6kx⁵ + (g1 − 2)x³ + 2
    return k * (hi ** 6 - lo ** 6) + Fraction((g1 - 2) * (hi ** 4 - lo ** 4), 4) + 2 * (hi - lo)


def check(k, g1, lo, hi):
    C = Fraction(g1, 2) - Fraction(k, 2) - 1
    f = lambda x: Fraction(k, 2) * x * x + Fraction(1) / x + C
    df = lambda x: Fraction(k * x ** 4 - x) / x ** 3
    g = lambda x: (1 + x * x) * f(x)
    dg = lambda x: 2 * x * f(x) + (1 + x * x) * df(x)
    xg = lambda x: (1 + x * x) * (Fraction(k, 2) * x ** 3 + 1 + C * x)
    h = Fraction(hi - lo, 4)
    area = 2 * h / 45 * sum(w * xg(lo + j * h) for j, w in enumerate((7, 32, 12, 32, 7)))      # exact for degree 5
    edge = lambda x: x ** 3 * dg(x) - 3 * x * x * g(x)
    return edge(hi) - edge(lo) + 6 * area
