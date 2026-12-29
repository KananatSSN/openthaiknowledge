"""ข้อ 28 — Chair and secretary from different districts: 54 ways; 3 of the other 7 make 35, less 4 that miss a district: 1,674.

``check`` lists the committees."""
from itertools import combinations, permutations
from math import comb

PARAMS = {'per': 3, 'members': 3}
ANSWER = 1674
VARIANTS = [{'members': 2}, {'per': 2}, {'per': 4, 'members': 2}]


def solve(per=3, members=3):
    n = 3 * per
    return n * (n - per) * (comb(n - 2, members) - comb(2 * per - 2, members))


def check(per=3, members=3):
    people = range(3 * per)                      # person i is from district i mod 3
    total = 0
    for a, b in permutations(people, 2):
        if a % 3 != b % 3:
            rest = [p for p in people if p not in (a, b)]
            total += sum({a % 3, b % 3} | {p % 3 for p in c} == {0, 1, 2} for c in combinations(rest, members))
    return total
