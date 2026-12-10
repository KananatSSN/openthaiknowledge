"""ข้อ 15 — all four students: 4! = 24; exactly three: C(4, 3)·S(4, 3)·3! = 4·6·6 = 144; total 168.

The answer is the count for g gifts and n students, at least m receiving. ``check`` tries every assignment."""

PARAMS = {'g': 4, 'n': 4, 'm': 3}
ANSWER = 168
VARIANTS = [{'m': 2}, {'g': 5}, {'g': 5, 'n': 3, 'm': 3}]


def solve(g=4, n=4, m=3):
    from math import comb, factorial
    def S2(a, b):
        return sum((-1) ** j * comb(b, j) * (b - j) ** a for j in range(b + 1)) // factorial(b)
    return sum(comb(n, k) * S2(g, k) * factorial(k) for k in range(m, n + 1))


def check(g=4, n=4, m=3):
    from itertools import product
    return sum(1 for f in product(range(n), repeat=g) if len(set(f)) >= m)
