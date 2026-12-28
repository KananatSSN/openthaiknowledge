"""ข้อ 67 — A = P and B = Q, so 12/y = 9/6 = x/10: y = 8, x = 15 and x + y = 23.

``check`` cross-multiplies in a search over quarters."""
from fractions import Fraction

PARAMS = {'ab': 12, 'bc': 9, 'pr': 10, 'rq': 6}
ANSWER = 23
VARIANTS = [{'pr': 14}, {'ab': 15}, {'bc': 12, 'pr': 9, 'rq': 8}]


def solve(ab=12, bc=9, pr=10, rq=6):
    k = Fraction(bc, rq)
    return k * pr + ab / k


def check(ab=12, bc=9, pr=10, rq=6):
    quarters = [Fraction(i, 4) for i in range(1, 400)]
    x = next(x for x in quarters if x * rq == pr * bc)
    y = next(y for y in quarters if y * bc == ab * rq)
    return x + y
