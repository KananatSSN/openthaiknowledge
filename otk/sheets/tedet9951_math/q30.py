"""ข้อ 30 — Of the 16 numbers with the digits 1 and 2, five do not fit.

``check`` crosses out two digits in all ways; s is the number."""
from itertools import combinations, product

PARAMS = {'s': '121212'}
ANSWER = 11
VARIANTS = [{'s': '112212'}]


def solve(s='121212'):
    return len({s[:a] + s[a + 1:b] + s[b + 1:] for a, b in combinations(range(6), 2)})


def check(s='121212'):
    count = 0
    for t in product(sorted(set(s)), repeat=4):
        place = 0
        for x in t:
            place = s.find(x, place) + 1
            if not place:
                break
        count += place > 0
    return count
