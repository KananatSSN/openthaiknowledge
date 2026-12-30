"""ข้อ 70 — Leave out "no 5" (8/9)ⁿ and "no even number" (5/9)ⁿ, and add back "neither" (4/9)ⁿ.

``check`` lists the draws for n = 1, 2, 3, 4 and finds the only bases that fit; p is the odd prime 5 of the divisor 2p."""
from itertools import product
from math import prod

PARAMS = {'p': 5}
ANSWER = '1 − (8/9)ⁿ − (5/9)ⁿ + (4/9)ⁿ'
VARIANTS = [{'p': 3}]


def solve(p=5):
    cards = range(1, 10)
    no_p, odd = (sum(c % d != 0 for c in cards) for d in (p, 2))
    neither = sum(c % p != 0 and c % 2 != 0 for c in cards)
    return f'1 − ({no_p}/9)ⁿ − ({odd}/9)ⁿ + ({neither}/9)ⁿ'


def check(p=5):
    counts = [sum(prod(t) % (2 * p) == 0 for t in product(range(1, 10), repeat=n)) for n in (1, 2, 3, 4)]
    found = [(x, y, z) for x in range(1, 9) for y in range(1, x + 1) for z in range(1, y)
             if all(9 ** n - x ** n - y ** n + z ** n == c for n, c in enumerate(counts, 1))]
    assert len(found) == 1
    x, y, z = found[0]
    return f'1 − ({x}/9)ⁿ − ({y}/9)ⁿ + ({z}/9)ⁿ'
