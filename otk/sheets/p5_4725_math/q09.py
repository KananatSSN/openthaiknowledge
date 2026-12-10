"""ข้อ 9 — only 75 mm = 7.5 cm is right (option 1); 625 cm = 6.25 m, 0.42 km = 42,000 cm and 81 m = 0.081 km.

Each option is (amount, millimetres per unit, claimed amount, millimetres per unit). The answer is the 1-based option whose two sides are equal. ``check`` compares both sides in millimetres."""

from fractions import Fraction

PARAMS = {'opts': [(75, 1, 7.5, 10), (625, 10, 62.5, 1000), (0.42, 1000000, 4200, 10), (81, 1000, 0.81, 1000000)]}
ANSWER = 1
VARIANTS = [{'opts': [(625, 10, 62.5, 1000), (75, 1, 7.5, 10), (0.42, 1000000, 4200, 10), (81, 1000, 0.81, 1000000)]}, {'opts': [(75, 1, 75, 10), (625, 10, 6.25, 1000), (0.42, 1000000, 4200, 10), (81, 1000, 0.81, 1000000)]}, {'opts': [(75, 1, 0.75, 10), (625, 10, 62.5, 1000), (0.42, 1000000, 42000, 10), (81, 1000, 0.81, 1000000)]}]


def solve(opts=[(75, 1, 7.5, 10), (625, 10, 62.5, 1000), (0.42, 1000000, 4200, 10), (81, 1000, 0.81, 1000000)]):
    ok = [i + 1 for i, (a, f, b, g) in enumerate(opts) if Fraction(str(a)) * f == Fraction(str(b)) * g]
    return ok[0] if len(ok) == 1 else None


def check(opts=[(75, 1, 7.5, 10), (625, 10, 62.5, 1000), (0.42, 1000000, 4200, 10), (81, 1000, 0.81, 1000000)]):
    for i, (a, f, b, g) in enumerate(opts):
        if round(a * f) == round(b * g):
            return i + 1
    return None
