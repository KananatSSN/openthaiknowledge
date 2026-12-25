"""ข้อ 26 — management has 5 people, 3 men and 2 women; the other 8 women split 4 and 4, so production has 4 men.
C(4, 3) · 4 / C(20, 4) = 16/4845.

``check`` labels every employee and lists every choice of 4."""
from fractions import Fraction
from itertools import combinations
from math import comb

PARAMS = {'staff': 20, 'men': 10, 'boss_men': 3, 'make': 8, 'sell': 7}
ANSWER = Fraction(16, 4845)
VARIANTS = [{'boss_men': 5}, {'men': 12}, {'make': 9, 'sell': 6}]


def solve(staff, men, boss_men, make, sell):
    women = Fraction(staff - men - (staff - make - sell - boss_men), 2)
    if women.denominator != 1:
        return None
    return Fraction(comb(make - int(women), 3) * int(women), comb(staff, 4))


def check(staff, men, boss_men, make, sell):
    for w in range(min(make, sell) + 1):
        people = (['Mm'] * (make - w) + ['Mf'] * w + ['Sm'] * (sell - w) + ['Sf'] * w
                  + ['Bm'] * boss_men + ['Bf'] * (staff - make - sell - boss_men))
        if len(people) == staff and sum(p[1] == 'm' for p in people) == men:
            teams = [sorted(t) for t in combinations(people, 4)]
            return Fraction(sum(t == ['Mm', 'Mm', 'Mm', 'Sf'] for t in teams), len(teams))
    return None
