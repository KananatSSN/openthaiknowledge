"""ข้อ 21 — the outer tangent gives d² − (b − a)² = 400 and the inner d² − (a + b)² = 256, so d² = 404, (a + b)² = 148 and a² + b² =
(148 + 4)/2 = 76.

The answer is a² + b² for AB (inner), CD (outer) and b − a. ``check`` places the circles and measures both tangents."""

from fractions import Fraction

PARAMS = {'inner': 16, 'outer': 20, 'diff': 2}
ANSWER = 76
VARIANTS = [{'diff': 4}, {'inner': 14}, {'inner': 10, 'outer': 15, 'diff': 3}]
TOL = 1e-9


def solve(inner=16, outer=20, diff=2):
    d2 = outer ** 2 + diff ** 2
    s2 = d2 - inner ** 2
    v = Fraction(s2 + diff ** 2, 2)
    return int(v) if v.denominator == 1 else float(v)


def check(inner=16, outer=20, diff=2):
    import math
    d = math.sqrt(outer ** 2 + diff ** 2)
    s = math.sqrt(d * d - inner ** 2)
    a, b = (s - diff) / 2, (s + diff) / 2
    assert abs(math.sqrt(d * d - (b - a) ** 2) - outer) < 1e-9 and abs(math.sqrt(d * d - (a + b) ** 2) - inner) < 1e-9
    v = a * a + b * b
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
