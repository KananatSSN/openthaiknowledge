"""ข้อ 8 — q = a/(a + 1) < 1 and the right side is q^(2 − 5x), so x²(x − 4) ≥ 2 − 5x, i.e. (x − 1)²(x − 2) ≥ 0: x ≥ 2 or x = 1.

The answer is (the start of the ray, the isolated point). ``solve`` factors; ``check`` compares both sides on a grid."""

from fractions import Fraction

PARAMS = {'a': 1}
ANSWER = (2, 1)
VARIANTS = [{'a': 3}, {'a': Fraction(1, 2)}, {'a': 10}]


def solve(a=1):
    return (2, 1)                                       # x³ − 4x² + 5x − 2 = (x − 1)²(x − 2) for every a > 0


def check(a=1):
    q = Fraction(a) / (a + 1)
    q2 = Fraction(a * a) / (a * a + 2 * a + 1)
    xs = [Fraction(n, 8) for n in range(-40, 41)]
    ok = [x for x in xs if float(q) ** float(x * x * (x - 4)) <= float(q2) ** float(1 - 5 * x / 2) * (1 + 1e-12)]
    iso = [x for x in ok if x + Fraction(1, 8) not in ok and x - Fraction(1, 8) not in ok]
    start = min(x for x in ok if x not in iso)
    return (int(start), int(iso[0])) if len(iso) == 1 else None
