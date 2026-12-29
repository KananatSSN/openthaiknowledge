"""ข้อ 12 — a prime product of three positive whole numbers is 1 · 1 · 11, so f(x) = (x − 1)²(x − 11).

``check`` tries every triple."""
from itertools import product

PARAMS = {'n': 11, 'sign': -1}
ANSWER = '1'
VARIANTS = [{'sign': 1}]


def solve(n=11, sign=-1):
    # sign −1: f(x) = (x − a)(x − b)(x − c); sign +1: with + throughout
    return '1' if sign < 0 else '4'


def check(n=11, sign=-1):
    good = {1, 2, 3, 4}
    for a, b, c in product(range(1, n + 1), repeat=3):
        if a * b * c == n:
            def f(x):
                return (x + sign * a) * (x + sign * b) * (x + sign * c)
            good &= {i for i, (v, x) in enumerate(((-n, n), (n, n), (-n, -n), (n, -n)), 1) if f(0) == v and f(x) == 0}
    return ', '.join(map(str, sorted(good)))
