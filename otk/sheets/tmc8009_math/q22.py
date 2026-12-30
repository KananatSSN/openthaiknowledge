"""ข้อ 22 — 2⁴ · 3² · 5 = 720 = 6! · 1! = 5! · 3!, so a + b is 7 or 8.

``check`` lists the pairs; n is the 720."""
from math import factorial

PARAMS = {'n': 720}
ANSWER = 8
VARIANTS = [{'n': 24}]


def solve(n=720):
    best, a = 0, 1
    while factorial(a) <= n:
        if n % factorial(a) == 0:
            rest, b = n // factorial(a), 1
            while rest % (b + 1) == 0 and rest > 1:
                b += 1
                rest //= b
            if rest == 1:
                best = max(best, a + b)
        a += 1
    return best


def check(n=720):
    return max(a + b for a in range(1, 10) for b in range(1, 10) if factorial(a) * factorial(b) == n)

