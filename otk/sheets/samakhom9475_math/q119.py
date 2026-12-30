"""ข้อ 119 — Within each year the quantities are all the same, so every index is 15/10 = 150%: option 4.

``check`` computes the four indices; q is the quantity of the last sweet in 2539."""
from fractions import Fraction

PARAMS = {'q': 4}
ANSWER = '4'
VARIANTS = [{'q': 6}]


def solve(q=4):
    # I₁ and I₄ are 150% in any case; the last sweet has price ratio 2, not 3/2
    return '4' if q == 4 else '3'


def check(q=4):
    old, new = (3, 3, 2, 2), (4, 4, 3, 4)
    base, now = (2, 2, 2, 2), (4, 4, 4, q)

    def index(w):
        return Fraction(sum(a * b for a, b in zip(new, w)), sum(a * b for a, b in zip(old, w)))
    i1, i2, i3, i4 = index(base), index(now), index([a + b for a, b in zip(base, now)]), index((1, 1, 1, 1))
    return {(True, False): '1', (False, True): '2', (False, False): '3', (True, True): '4'}[i1 == i2, i3 == i4]
