"""ข้อ 31 — f(1) = 2 gives 5³ = 125, f(2) odd gives 3·5³ = 375 and both together 3·5² = 75: 125 + 375 − 75.

The question means "m is some odd number". ``check`` lists all 5⁴ functions."""
from itertools import product

PARAMS = {'a': 4, 'b': 5}
ANSWER = 425
VARIANTS = [{'b': 4}, {'a': 3}]


def solve(a=4, b=5):
    odd = (b + 1) // 2
    return b ** (a - 1) + odd * b ** (a - 1) - odd * b ** (a - 2)


def check(a=4, b=5):
    return sum(f[0] == 2 or f[1] % 2 == 1 for f in product(range(1, b + 1), repeat=a))
