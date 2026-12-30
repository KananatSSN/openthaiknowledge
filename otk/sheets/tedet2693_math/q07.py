"""ข้อ 7 — 4 baht for 10 g; the others cost 5.04, 10, 8.13 and 6 baht. The answer is the option number.

``check`` compares by multiplying; o lists grams and baht."""
from fractions import Fraction

PARAMS = {'o': ((75, 30), (125, 63), (20, 20), (80, 65), (140, 84))}
ANSWER = 1
VARIANTS = [{'o': ((125, 63), (75, 30), (20, 20), (80, 65), (140, 84))}]


def solve(o=((75, 30), (125, 63), (20, 20), (80, 65), (140, 84))):
    p = [Fraction(10 * b, g) for g, b in o]
    return p.index(min(p)) + 1


def check(o=((75, 30), (125, 63), (20, 20), (80, 65), (140, 84))):
    return next(k for k, (g, b) in enumerate(o, 1) if all(b * h <= c * g for h, c in o))

