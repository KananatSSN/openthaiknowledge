"""ข้อ 11 — 5.574 and 2.796.

``check`` tries the digits; s and d are the sum and the difference in thousandths."""
from itertools import product

PARAMS = {'s': 8370, 'd': 2778}
ANSWER = 22
VARIANTS = [{'s': 8771, 'd': 4375}]


def solve(s=8370, d=2778):
    x, y = (s + d) // 2, (s - d) // 2
    assert x % 1000 // 10 == 57 and y // 1000 == 2 and y // 10 % 10 == 9
    return x // 1000 + x % 10 + y // 100 % 10 + y % 10


def check(s=8370, d=2778):
    return next(a + b + c + e for a, b, c, e in product(range(10), repeat=4) if 1000 * a + 570 + b + 2090 + 100 * c + e == s and 1000 * a + 570 + b - 2090 - 100 * c - e == d)

