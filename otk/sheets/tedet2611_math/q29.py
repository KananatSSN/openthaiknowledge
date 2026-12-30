"""ข้อ 29 — 4 of the ten with 70 points have question 1 right, the other six only 3 and 4.

``check`` tries how the ten are shared out; f is the 14 pupils."""
from itertools import product

PARAMS = {'f': 14}
ANSWER = 6
VARIANTS = [{'f': 16}]


def solve(f=14):
    return 10 - (f - 3 - 7)


def check(f=14):
    def ways(points):
        return [s for s in product((0, 1), repeat=4) if sum(v * w for v, w in zip(s, (10, 20, 30, 40))) == points]
    assert [len(ways(p)) for p in (100, 90, 80, 70)] == [1, 1, 1, 2]
    sure = [(ways(100)[0], 3), (ways(90)[0], 5), (ways(80)[0], 7)]
    for n in range(11):
        pupils = sure + [(ways(70)[0], n), (ways(70)[1], 10 - n)]
        if sum(k for s, k in pupils if s[0]) == f:
            return sum(k for s, k in pupils if sum(s) == 2)
    return None

