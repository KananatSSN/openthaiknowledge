"""ข้อ 21 — 69.6% of 22,785 over three years is 5,286 tonnes a year. The answer is the option number.

``check`` works in thousandths; c is the 4,500 tonnes and w the 15.8% of wood in tenths."""
from fractions import Fraction

PARAMS = {'c': 4500, 'w': 158}
ANSWER = 4
VARIANTS = [{'c': 5500, 'w': 200}]


def solve(c=4500, w=158):
    glass = 1000 - 486 - 174 - w
    # nothing is said about where the metal comes from, so sentence 3 does not follow
    facts = [glass < w, 486 > 500, False, Fraction(22785 * 696, 3000) > c, 696 > 2 * 486]
    return facts.index(True) + 1 if sum(facts) == 1 else None


def check(c=4500, w=158):
    tonnes = lambda p: Fraction(22785 * p, 1000)
    glass = 22785 - tonnes(486) - tonnes(174) - tonnes(w)
    ok = []
    if glass < tonnes(w):
        ok.append(1)
    if 2 * tonnes(486) > 22785:
        ok.append(2)
    if tonnes(696) > 3 * c:
        ok.append(4)
    if tonnes(696) > 2 * tonnes(486):
        ok.append(5)
    return ok[0] if len(ok) == 1 else None

