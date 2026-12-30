"""ข้อ 29 — Both numbers at least 5: 96² = 9216. Both below 5: (1, 4), (3, 4) and reversed: 4. Together 9220.

``check`` adds the factorials; n is the 100."""
from math import factorial

PARAMS = {'n': 100}
ANSWER = 9220
VARIANTS = [{'n': 20}]


def solve(n=100):
    r = (1, 2, 1, 4)
    return (n - 4) ** 2 + sum((a + b) % 5 == 0 for a in r for b in r)


def check(n=100):
    f = [factorial(k) for k in range(1, n + 1)]
    return sum((a + b) % 5 == 0 for a in f for b in f)
