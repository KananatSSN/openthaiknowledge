"""ข้อ 25 — 1/n tends to 0 and 1 + 1/2 + 1/3 + … has no sum.

``check`` works out partial sums."""
from fractions import Fraction as F

PARAMS = {'limit': F(2, 3)}                     # the limit named in option 3
ANSWER = '4'
VARIANTS = [{'limit': F(3, 4)}]


def solve(limit=F(2, 3)):
    return '4' if limit == 1 / (1 + F(1, 2)) else '3, 4'


def check(limit=F(2, 3)):
    one = all(sum(2 ** (k - 1) for k in range(1, n + 1)) == 2 ** n - 1 for n in range(1, 30))
    two = abs(sum(0.5 ** k for k in range(60)) - sum(0.5 ** k for k in range(59))) < 1e-9
    three = abs(sum((-0.5) ** k for k in range(60)) - limit) < 1e-9
    # each block of 1/n from 2ᵏ + 1 to 2ᵏ⁺¹ adds at least a half
    four = not all(sum(1 / n for n in range(2 ** k + 1, 2 ** (k + 1) + 1)) >= 0.5 for k in range(14))
    return ', '.join(str(i) for i, t in enumerate((one, two, three, four), 1) if not t)
