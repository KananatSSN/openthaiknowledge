"""ข้อ 29 — Both numbers at least 3: 98² = 9604, and 1! + 2! = 3 gives two more pairs: 9606.

``check`` adds the factorials; n is the 100."""
from math import factorial

PARAMS = {'n': 100}
ANSWER = 9606
VARIANTS = [{'n': 20}]


def solve(n=100):
    return (n - 2) ** 2 + 2


def check(n=100):
    f = [factorial(k) for k in range(1, n + 1)]
    return sum((a + b) % 3 == 0 for a in f for b in f)

