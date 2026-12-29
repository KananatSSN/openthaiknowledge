"""ข้อ 34 — Men 10!/(2!⁴·2!), women 9!/(2!⁴·1!): together 10!9!/2⁹.

``check`` fills the departments one after another."""
from math import comb, factorial

PARAMS = {'women': 9}
ANSWER = factorial(10) * factorial(9) // 2 ** 9
VARIANTS = [{'women': 8}]


def solve(women=9):
    return factorial(10) // (2 ** 4 * 2) * factorial(women) // (2 ** 4 * factorial(women - 8))


def check(women=9):
    n = 1
    for k in range(4):
        n *= comb(10 - 2 * k, 2) * comb(women - 2 * k, 2)
    return n
