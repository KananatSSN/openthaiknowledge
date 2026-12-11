"""ข้อ 8 — the sum is the binomial expansion of (7 − 5)⁶ = 64.

``check`` adds the seven terms."""
import math

PARAMS = {'n': 6, 'a': 7, 'b': 5}
ANSWER = 64
VARIANTS = [{'n': 5}, {'a': 10, 'b': 7, 'n': 4}, {'a': 3, 'b': 5, 'n': 7}]


def solve(n=6, a=7, b=5):
    return (a - b) ** n


def check(n=6, a=7, b=5):
    return sum((-1) ** r * math.comb(n, r) * a ** (n - r) * b ** r for r in range(n + 1))
