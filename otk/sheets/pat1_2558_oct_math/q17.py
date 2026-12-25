"""ข้อ 17 — of the C(8, 4) = 70 patterns, 5 keep the boys apart, 5 keep the girls apart and 2 do both: 8/70 = 4/35.

``check`` lists every pattern of boys and girls."""
from fractions import Fraction
from itertools import combinations
from math import comb

PARAMS = {'boys': 4, 'girls': 4}
ANSWER = Fraction(4, 35)
VARIANTS = [{'boys': 3, 'girls': 3}, {'girls': 3}, {'boys': 5, 'girls': 3}]


def solve(boys, girls):
    both = {0: 2, 1: 1}.get(abs(boys - girls), 0)
    return Fraction(comb(girls + 1, boys) + comb(boys + 1, girls) - both, comb(boys + girls, boys))


def check(boys, girls):
    rows = [''.join('b' if i in s else 'g' for i in range(boys + girls)) for s in combinations(range(boys + girls), boys)]
    return Fraction(sum('bb' not in r or 'gg' not in r for r in rows), len(rows))
