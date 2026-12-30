"""ข้อ 3 — The hexagon, the triangle and the parallelogram.

``check`` compares three times the shaded part with twice the whole; s lists the areas of the parts and the number of shaded ones, the circle in hundredths."""
from fractions import Fraction

PARAMS = {'s': (((1, 1, 1, 1, 1, 1), 4), ((27, 45, 28), 2), ((1, 1, 1), 1), ((1, 1, 1), 2), ((1, 1, 1, 1, 1, 1, 1, 1, 1), 6))}
ANSWER = 3
VARIANTS = [{'s': (((1, 1, 1, 1, 1, 1), 4), ((27, 45, 28), 2), ((1, 1, 1), 2), ((1, 1, 1), 2), ((1, 1, 1, 1, 1, 1, 1, 1, 1), 6))}]


def solve(s=(((1, 1, 1, 1, 1, 1), 4), ((27, 45, 28), 2), ((1, 1, 1), 1), ((1, 1, 1), 2), ((1, 1, 1, 1, 1, 1, 1, 1, 1), 6))):
    return sum(Fraction(sum(p[:n]), sum(p)) == Fraction(2, 3) for p, n in s)


def check(s=(((1, 1, 1, 1, 1, 1), 4), ((27, 45, 28), 2), ((1, 1, 1), 1), ((1, 1, 1), 2), ((1, 1, 1, 1, 1, 1, 1, 1, 1), 6))):
    count = 0
    for parts, n in s:
        shaded, white = sum(parts[:n]), sum(parts[n:])
        count += shaded == white + white
    return count

