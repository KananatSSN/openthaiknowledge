"""ข้อ 1.25 — the upper band is ½(22/7)(21² − 14²) = 385 and the lower ½(22/7)(14² − 7²) = 231: 616.

The answer is the shaded area with π = 22/7. ``check`` integrates half-annuli numerically and rescales π."""

from fractions import Fraction

PARAMS = {'big': 42, 'inner': 28, 'low': 28, 'small': 14}
ANSWER = 616
VARIANTS = [{'big': 56}, {'small': 7}, {'inner': 14}]
TOL = 1e-3
NOTE = 'The arcs are read as the transcript describes them.'


def solve(big=42, inner=28, low=28, small=14):
    h = lambda D, d: Fraction(22, 7) * (Fraction(D, 2) ** 2 - Fraction(d, 2) ** 2) / 2
    v = h(big, inner) + h(low, small)
    return int(v) if v.denominator == 1 else float(v)


def check(big=42, inner=28, low=28, small=14):
    import math
    def half_annulus(D, d):
        R, r = D / 2, d / 2
        n = 20000
        area = sum((math.sqrt(max(0, R * R - x * x)) - math.sqrt(max(0, r * r - x * x))) for x in (-R + (i + 0.5) * 2 * R / n for i in range(n))) * 2 * R / n
        return area * (22 / 7) / math.pi
    v = half_annulus(big, inner) + half_annulus(low, small)
    return int(round(v)) if abs(v - round(v)) < 0.05 else v
