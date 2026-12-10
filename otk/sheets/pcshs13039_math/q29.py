"""ข้อ 2.14 — of the C(8, 2) = 28 pairs, those worth at most 50 baht are 10+10, 20+20 and four 10+20: 22 of 28, i.e. 11/14.

The answer is the probability. ``solve`` counts by values; ``check`` lists every pair of coupons."""

PARAMS = {'vals': (10, 20, 50, 100), 'each': 2, 'over': 50}
ANSWER = 11 / 14
VARIANTS = [{'over': 100}, {'each': 3}, {'vals': (5, 10, 20, 50)}]
TOL = 1e-12


def solve(vals=(10, 20, 50, 100), each=2, over=50):
    from math import comb
    good = 0
    for i, u in enumerate(vals):
        for v in vals[i:]:
            ways = comb(each, 2) if u == v else each * each
            good += ways * (u + v > over)
    return good / comb(len(vals) * each, 2)


def check(vals=(10, 20, 50, 100), each=2, over=50):
    from itertools import combinations
    coupons = [v for v in vals for _ in range(each)]
    pairs = list(combinations(range(len(coupons)), 2))
    return sum(coupons[i] + coupons[j] > over for i, j in pairs) / len(pairs)
