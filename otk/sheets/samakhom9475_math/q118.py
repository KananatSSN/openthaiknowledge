"""ข้อ 118 — Nine different consonants with ร twice: 3360 arrangements with both, 15,120 without: 3360/18,480 = 2/11.

``check`` lists the different arrangements; n is the number of letters taken."""
from itertools import permutations
from math import comb, factorial, perm

PARAMS = {'n': 5}
ANSWER = 2 / 11
VARIANTS = [{'n': 4}]


def solve(n=5):
    both = comb(8, n - 2) * factorial(n) // 2
    return both / (both + perm(9, n))


def check(n=5):
    rows = set(permutations('กรงทพมหนคร', n))
    return sum(r.count('ร') == 2 for r in rows) / len(rows)
