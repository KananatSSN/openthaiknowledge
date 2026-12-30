"""ข้อ 23 — The solutions are 21 · 55, 26 · 64, 39 · 50, 51 · 22 and 53 · 25; the greatest digit sum is 2 + 6 + 6 + 4 = 18 (26 · 64 = 1664).

No option is 18; the printed key gives 13, the sum for 21 · 55 = 1155. ``check`` tests all pairs of numbers; k is the first digit."""
from itertools import product

PARAMS = {'k': 1}
ANSWER = 18
VARIANTS = [{'k': 2}]


def solve(k=1):
    # CD(AB − 1) = 1000k + 100B
    best = None
    for a, b in product(range(1, 10), range(10)):
        q, r = divmod(1000 * k + 100 * b, 10 * a + b - 1)
        if r == 0 and 10 <= q <= 99:
            s = a + b + q // 10 + q % 10
            best = s if best is None else max(best, s)
    return best


def check(k=1):
    sums = []
    for m in range(10, 100):
        for n in range(10, 100):
            if str(m * n) == str(k) + str(m)[1] + str(n):
                sums.append(sum(map(int, str(m) + str(n))))
    return max(sums) if sums else None
