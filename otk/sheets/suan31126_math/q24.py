"""ข้อ 24 — inside the 2 m track the field is 50 m straight with 28 m wide ends: 50 × 28 + (22/7) × 14² = 2016 m², at 230 baht a square
metre: 463,680 baht.

The answer is the cost. 32 m is read as the outer width. ``check`` integrates the field numerically and rescales π."""

from fractions import Fraction

PARAMS = {'straight': 50, 'outer': 32, 'track': 2, 'rate': 230}
ANSWER = 463680
VARIANTS = [{'rate': 200}, {'straight': 60}, {'outer': 46}]


def solve(straight=50, outer=32, track=2, rate=230):
    w = outer - 2 * track
    area = straight * w + Fraction(22, 7) * Fraction(w, 2) ** 2
    v = area * rate
    return int(v) if v.denominator == 1 else float(v)


def check(straight=50, outer=32, track=2, rate=230):
    import math
    w = outer - 2 * track
    r = w / 2
    n = 20000
    disk = sum(2 * math.sqrt(max(0.0, r * r - (-r + (i + 0.5) * 2 * r / n) ** 2)) for i in range(n)) * 2 * r / n
    area = straight * w + disk * (22 / 7) / math.pi
    v = area * rate
    return int(round(v)) if abs(v - round(v)) < 1.0 else v
