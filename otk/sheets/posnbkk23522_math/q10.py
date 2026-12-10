"""ข้อ 10 — the solutions of x + z = 3y, x² + y² + z² = 230 in positive integers include (13, 6, 5), giving 7⁵ = 16807, the largest (x − y)ᶻ.

The answer is the maximum for the sum of squares T. ``solve`` loops y and x; ``check`` loops x and z."""

from fractions import Fraction

PARAMS = {'T': 230}
ANSWER = 16807
VARIANTS = [{'T': 30}, {'T': 50}, {'T': 62}]


def solve(T=230):
    best = None
    for y in range(1, 100):
        for x in range(1, 3 * y):
            z = 3 * y - x
            if z >= 1 and x * x + y * y + z * z == T:
                v = Fraction(x - y) ** z
                best = v if best is None or v > best else best
    v = best
    return int(v) if v.denominator == 1 else float(v)


def check(T=230):
    best = None
    for x in range(1, 100):
        for z in range(1, 100):
            if (x + z) % 3 == 0:
                y = (x + z) // 3
                if x * x + y * y + z * z == T:
                    v = (x - y) ** z if x - y >= 0 else Fraction(x - y) ** z
                    best = v if best is None or v > best else best
    v = Fraction(best)
    return int(v) if v.denominator == 1 else float(v)
