"""ข้อ 16 — A sells most (24%) and D is third (20%): 4% of 200,000 = 8,000.

"อื่น ๆ" is not a brand. ``check`` works in phones."""
from fractions import Fraction

PARAMS = {'share': (24, 19, 22, 20), 'total': 200000, 'place': 3}
ANSWER = 8000
VARIANTS = [{'total': 150000}, {'place': 2}, {'share': (30, 15, 25, 18)}]


def solve(share=(24, 19, 22, 20), total=200000, place=3):
    s = sorted(share, reverse=True)
    return Fraction(total * (s[0] - s[place - 1]), 100)


def check(share=(24, 19, 22, 20), total=200000, place=3):
    phones = [Fraction(total * p, 100) for p in share]
    best = max(phones)
    for _ in range(place - 1):
        phones.remove(max(phones))
    return best - max(phones)
