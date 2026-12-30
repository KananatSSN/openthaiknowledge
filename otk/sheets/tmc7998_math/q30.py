"""ข้อ 30 — In pool lengths B swims 30 and A 75. They meet when the difference or the sum of the ways is even: 22 + 52 times, 7 of them common: 67.

``check`` follows both swimmers in small exact steps; way is the 750 m."""
from fractions import Fraction

PARAMS = {'way': 750}
ANSWER = 67
VARIANTS = [{'way': 500}]


def solve(way=750):
    t = Fraction(way, 25)
    same, opposite, both = t * 3 / 4, t * 7 / 4, t / 4
    return int(same) + int(opposite) - int(both)


def check(way=750):
    def place(s):
        s %= 2
        return s if s <= 1 else 2 - s
    # B is at a multiple of 1/21 of a length at every meeting (4k/3 or 4m/7): steps of 1/84 are fine enough
    last = 84 * way // 25
    return sum(place(Fraction(5 * k, 168)) == place(Fraction(k, 84)) for k in range(1, last + 1))
