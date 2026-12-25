"""ข้อ 20 — the women sit in 3! ways, and for each only 2 orders of the men keep every couple apart: 12.

``n`` is the 4 couples. ``solve`` uses Touchard's formula; ``check`` lists the seatings."""
from itertools import permutations
from math import comb, factorial

PARAMS = {'n': 4}
ANSWER = 12
VARIANTS = [{'n': 3}, {'n': 5}, {'n': 6}]


def solve(n):
    orders = sum((-1) ** k * 2 * n * comb(2 * n - k, k) // (2 * n - k) * factorial(n - k) for k in range(n + 1))
    return factorial(n - 1) * orders


def check(n):
    count = 0
    for women in permutations(range(1, n)):
        women = (0,) + women                              # woman 0 keeps her seat
        for men in permutations(range(n)):                # men[k] sits between women k and k + 1
            count += all(men[k] not in (women[k], women[(k + 1) % n]) for k in range(n))
    return count
