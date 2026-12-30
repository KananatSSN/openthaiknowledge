"""ข้อ 21 — 7 lies in all three, and 4, 5 and 6 in two of them.

``check`` tries all orders; m is the largest number."""
from itertools import combinations, permutations

PARAMS = {'m': 7}
ANSWER = 15
VARIANTS = [{'m': 8}]


def solve(m=7):
    best = {}
    for a, b, c, d, e, f, g in permutations(range(m - 6, m + 1)):
        s = g + a + d + c
        if s == a + e + d + b == c + d + b + f:
            best.setdefault(s, set()).add(a + b + c)
    assert len(best[max(best)]) == 1
    return best[max(best)].pop()


def check(m=7):
    # three equal sums: 3 S = everything + (A + B + C) + 2 D
    numbers = set(range(m - 6, m + 1))
    all_ways = []
    for d in numbers:
        for three in combinations(sorted(numbers - {d}), 3):
            s, rest = divmod(sum(numbers) + sum(three) + 2 * d, 3)
            if rest == 0 and {s - d - x - y for x, y in combinations(three, 2)} == numbers - {d, *three}:
                all_ways.append((s, sum(three)))
    return max(all_ways)[1]

