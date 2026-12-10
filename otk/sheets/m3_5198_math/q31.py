"""ข้อ 31 — (4/3)πr³ = 12348π gives r³ = 9261, r = 21, and the area 4π·441 = 1764π = 5544 with π = 22/7 (option 4).

The answer is the area for volume Vπ. ``check`` finds r by bisection."""

from fractions import Fraction

PARAMS = {'V': 12348, 'pi': '22/7'}
ANSWER = 5544
VARIANTS = [{'V': 288}, {'V': 36}, {'V': 972}]
TOL = 1e-6
NOTE = 'π = 22/7, which the printed options assume.'


def solve(V=12348, pi='22/7'):
    r3 = Fraction(3 * V, 4)
    r = round(r3 ** Fraction(1, 3) if False else float(r3) ** (1 / 3))
    assert r ** 3 == r3
    v = 4 * Fraction(pi) * r * r
    return int(v) if v.denominator == 1 else float(v)


def check(V=12348, pi='22/7'):
    lo, hi = 0.0, 1000.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if 4 / 3 * m ** 3 < V else (lo, m)
    v = 4 * float(Fraction(pi)) * lo * lo
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
