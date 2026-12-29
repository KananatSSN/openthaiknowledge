"""ข้อ 29 — all orders 8!/(3! 3!) less those with green and blue side by side, 2 · 7!/(3! 3!).

``check`` places green and blue, then the reds."""
from math import comb, factorial

PARAMS = {'red': 3, 'yellow': 3}
ANSWER = 840
VARIANTS = [{'red': 2}, {'yellow': 4}]


def solve(red=3, yellow=3):
    n = red + yellow + 2
    same = factorial(red) * factorial(yellow)
    return (factorial(n) - 2 * factorial(n - 1)) // same


def check(red=3, yellow=3):
    n = red + yellow + 2
    return sum(abs(g - b) > 1 for g in range(n) for b in range(n)) * comb(n - 2, red)
