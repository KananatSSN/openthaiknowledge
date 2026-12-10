"""ข้อ 15 — 4 oranges in 2 baskets with an even number in each: 0+4, 2+2, 4+0, so 3 ways (option 1).

The baskets are told apart and the oranges are not. The answer is the number of ways. ``check`` lists every split."""

PARAMS = {'n': 4, 'b': 2}
ANSWER = 3
VARIANTS = [{'n': 6}, {'n': 8}, {'n': 6, 'b': 3}]


def solve(n=4, b=2):
    from math import comb
    m = n // 2
    return comb(m + b - 1, b - 1) if n % 2 == 0 else 0


def check(n=4, b=2):
    from itertools import product
    return sum(1 for c in product(range(0, n + 1, 2), repeat=b) if sum(c) == n)
