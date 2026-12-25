"""ข้อ 29 — m(n − 1)² = n(n² + 1), so (n − 1)² divides 2n: n = 2, m = 10 and the sum is 12.

``c`` is the 2 on the right. ``solve`` finds m from n; ``check`` tests the printed equation."""
from fractions import Fraction

PARAMS = {'c': 2}
ANSWER = 12
VARIANTS = [{'c': 3}, {'c': 4}, {'c': 5}]


def solve(c):
    sums = []
    for n in range(-9 * c, 9 * c + 1):
        d = n * n - c * n + 1
        if n and d and n * (n * n + 1) % d == 0:
            m = n * (n * n + 1) // d
            if m not in (0, n):
                sums.append(m + n)
    return max(sums)


def check(c):
    return max(m + n for m in range(-200, 201) for n in range(-60, 61)
               if m and n and m != n and Fraction(1, m * n) + Fraction(n, m) == Fraction(c, m - n))
