"""ข้อ 30 — p = 2⁵¹ · 3²⁴ · 5¹¹ · 7⁶ · 11², so there are 26 · 13 · 6 · 4 · 2 = 16224 square divisors.

``check`` factors p itself; last is the 12."""
from math import factorial

PARAMS = {'last': 12}
ANSWER = 16224
VARIANTS = [{'last': 9}]


def solve(last=12):
    total = 1
    for p in (2, 3, 5, 7, 11):
        e = 0
        for n in range(5, last + 1):
            q = p
            while q <= n:
                e += n // q
                q *= p
        total *= e // 2 + 1
    return total


def check(last=12):
    p = 1
    for n in range(5, last + 1):
        p *= factorial(n)
    count = 1
    for d in range(2, 13):
        e = 0
        while p % d == 0:
            p //= d
            e += 1
        count *= e // 2 + 1
    assert p == 1
    return count
