"""ข้อ 21 — 2x⁴ + x³ − 29x² − 16x − 48 = (x − 4)(x + 4)(2x² + x + 3) has two real roots; 6669 = 3³·13·19 has 16 factors; sin z is 0 five times and ±1 four times: 2 + 16 − 9 = 9.

``check`` counts sign changes and lists the factors."""
from math import pi, sin

PARAMS = {'n': 6669}
ANSWER = 9
VARIANTS = [{'n': 100}]


def solve(n=6669):
    factors, p = 1, 2
    while n > 1:
        k = 0
        while n % p == 0:
            n, k = n // p, k + 1
        factors, p = factors * (k + 1), p + 1
    return 2 + factors - (5 + 4)


def check(n=6669):
    def f(x):
        return 2 * x ** 4 + x ** 3 - 29 * x * x - 16 * x - 48
    grid = [-30.05 + k / 10 for k in range(602)]
    roots = sum(f(x) * f(y) < 0 for x, y in zip(grid, grid[1:]))
    angles = [k * pi / 180 for k in range(-360, 361)]
    zeros = sum(abs(sin(z) - sin(z) ** 3) < 1e-9 for z in angles)
    return roots + sum(n % k == 0 for k in range(1, n + 1)) - zeros
