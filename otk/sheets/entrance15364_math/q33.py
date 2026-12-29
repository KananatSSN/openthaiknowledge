"""ข้อ 33 — 14 + 8 + 10 + 5 = 37 members play two or more: 5/80 · 36/79 · 1.

``check`` fills the regions from the counts and lists pairs of officers."""
from fractions import Fraction as F
from itertools import product

PARAMS = {'n': 80, 'f': 49, 'b': 40, 't': 33, 'all3': 5, 't_only': 10, 'b_only': 13, 'bt': 13}
ANSWER = F(9, 316)
VARIANTS = [{'all3': 4, 'n': 81}, {'all3': 6, 'n': 79}]


def solve(n=80, f=49, b=40, t=33, all3=5, t_only=10, b_only=13, bt=13):
    two_up = (b - b_only) + (t - t_only) - bt
    return F(all3, n) * F(two_up - 1, n - 1)


def check(n=80, f=49, b=40, t=33, all3=5, t_only=10, b_only=13, bt=13):
    region = {'B': b_only, 'T': t_only, 'FBT': all3, 'BT': bt - all3}
    region['FB'] = b - b_only - bt
    region['FT'] = t - t_only - bt
    region['F'] = f - region['FB'] - region['FT'] - all3
    people = [k for k, v in region.items() for _ in range(v)]
    assert len(people) == n
    good = sum(i != j and people[i] == 'FBT' and len(people[j]) > 1 for i, j in product(range(n), repeat=2))
    return F(good, n * (n - 1))
