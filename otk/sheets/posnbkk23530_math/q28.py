"""ข้อ 28 — of A's seven members, {1}, {7}, {1, 5}, {5, 7} are also subsets of A (members of P(A)); A − B always holds 1, 5, 7, so
|A − B| = 4 needs exactly three of those four in B; the other 124 subsets are free: 4·2¹²⁴ = 2¹²⁶.

The answer is |S| for |A − B| = k. ``solve`` counts by the four special subsets; ``check`` builds P(A) with frozensets."""

PARAMS = {'k': 4}
ANSWER = 85070591730234615865843651857942052864
VARIANTS = [{'k': 5}, {'k': 3}, {'k': 7}]


def solve(k=4):
    from math import comb
    numbers, special, total = 3, 4, 2 ** 7
    need_out = k - numbers
    if not 0 <= need_out <= special:
        return 0
    return comb(special, need_out) * 2 ** (total - special)


def check(k=4):
    from itertools import combinations
    els = [1, 5, 7, frozenset({1}), frozenset({7}), frozenset({1, 5}), frozenset({5, 7})]
    power = [frozenset(c) for r in range(8) for c in combinations(els, r)]
    in_power = [x for x in els if x in set(power)]
    tot = 0
    for r in range(len(in_power) + 1):
        for chosen in combinations(in_power, r):
            if len(els) - len(chosen) == k:
                tot += 2 ** (len(power) - len(in_power))
    return tot
