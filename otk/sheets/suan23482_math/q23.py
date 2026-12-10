"""ข้อ 23 — jazz is 10% (100 pupils), 50 of them boys, so 50 girls; pop has 250 pupils: 20%.

The answer is the percentage. ``check`` counts pupils."""

from fractions import Fraction

PARAMS = {'n': 1000, 'pct': (35, 25, 30), 'boys_jazz': 50}
ANSWER = 20
VARIANTS = [{'boys_jazz': 40}, {'pct': (30, 25, 30)}, {'n': 2000, 'boys_jazz': 150}]


def solve(n=1000, pct=(35, 25, 30), boys_jazz=50):
    jazz = Fraction(n * (100 - sum(pct)), 100)
    pop = Fraction(n * pct[1], 100)
    v = (jazz - boys_jazz) * 100 / pop
    return int(v) if v.denominator == 1 else float(v)


def check(n=1000, pct=(35, 25, 30), boys_jazz=50):
    counts = {"rock": n * pct[0] // 100, "pop": n * pct[1] // 100, "classic": n * pct[2] // 100}
    counts["jazz"] = n - sum(counts.values())
    v = 100 * (counts["jazz"] - boys_jazz) / counts["pop"]
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
