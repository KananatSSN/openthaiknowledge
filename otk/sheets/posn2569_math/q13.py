"""ข้อ 13 — the first digit is in place 1 and the second in place 3, 4, 5 or 6 (4 ways); the vowels give P(5, 4) = 120 and the digits
10²: 48000.

The answer is the count for v vowels, m letters, d digits. ``check`` walks every digit-position pair and counts fillings."""

PARAMS = {'v': 5, 'm': 4, 'd': 10}
ANSWER = 48000
VARIANTS = [{'d': 4}, {'v': 6}, {'v': 6, 'm': 3, 'd': 5}]


def solve(v=5, m=4, d=10):
    from math import perm
    L = m + 2
    return (L - 2) * perm(v, m) * d * d


def check(v=5, m=4, d=10):
    from itertools import combinations, permutations, product
    L = m + 2
    cnt = 0
    for p, q in combinations(range(L), 2):
        if p != 0 or q - p == 1:
            continue
        for _ in permutations(range(v), m):
            for _ in product(range(d), repeat=2):
                cnt += 1
    return cnt
