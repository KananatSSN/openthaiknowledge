"""ข้อ 2.6 — a : b : c = b³ : c³ : a³ forces a = b = c (if a > b then b³ > c³ … a contradiction), so the value is a⁴/(4a⁴) = 1/4.

The answer is the value. ``check`` searches positive triples for the proportion."""

from fractions import Fraction

PARAMS = {'k': 4}
ANSWER = 0.25
VARIANTS = [{'k': 8}, {'k': 2}, {'k': 5}]


def solve(k=4):
    a = b = c = Fraction(3)
    return float((a * a + (b - c)) ** 2 / (k * a * b * c * c))


def check(k=4):
    out = set()
    for a in range(1, 13):
        for b in range(1, 13):
            for c in range(1, 13):
                if a * c ** 3 == b * b ** 3 and b * a ** 3 == c * c ** 3:
                    out.add(Fraction((a * a + (b - c)) ** 2, k * a * b * c * c))
    return float(out.pop()) if len(out) == 1 else None
