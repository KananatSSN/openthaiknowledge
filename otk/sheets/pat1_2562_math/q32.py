"""ข้อ 32 — C(10, 2)C(7, 4) + C(10, 3)C(7, 3) = 5775 committees, less the 35 + 280 with both ก and ข, leaves 5460.

ก and ข are both men (นาย). ``check`` lists every committee."""
from itertools import combinations
from math import comb

PARAMS = {'men': 10, 'women': 7, 'size': 6, 'min_men': 2, 'min_women': 3}
ANSWER = 5460
VARIANTS = [{'men': 6}, {'size': 5, 'women': 5}, {'men': 5, 'women': 6, 'min_men': 3, 'min_women': 1}]


def solve(men, women, size, min_men, min_women):
    return sum((comb(men, m) - (comb(men - 2, m - 2) if m >= 2 else 0)) * comb(women, size - m)
               for m in range(min_men, size - min_women + 1))


def check(men, women, size, min_men, min_women):
    total = 0
    for team in combinations(range(men + women), size):  # men are 0 … men − 1; ก, ข are 0 and 1
        m = sum(p < men for p in team)
        total += m >= min_men and size - m >= min_women and not (0 in team and 1 in team)
    return total
