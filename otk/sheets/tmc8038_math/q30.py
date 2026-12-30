"""ข้อ 30 — p = 2⁴⁴ · 3²¹ · 5⁹ · 7⁶ · 11², so there are 23 · 11 · 5 · 4 · 2 = 10120 square divisors.

``check`` counts the divisors one prime after the other; first and last are the 7 and the 12."""
from math import factorial, prod

PARAMS = {'first': 7, 'last': 12}
ANSWER = 10120
VARIANTS = [{'first': 3, 'last': 6}]


def solve(first=7, last=12):
    e = {}
    for n in range(first, last + 1):
        for p in (2, 3, 5, 7, 11):
            q = p
            while q <= n:
                e[p] = e.get(p, 0) + n // q
                q *= p
    return prod(v // 2 + 1 for v in e.values())


def check(first=7, last=12):
    n = prod(factorial(k) for k in range(first, last + 1))
    odd = {1: False}                                        # divisor -> has it an odd exponent
    p = 2
    while n > 1:
        e = 0
        while n % p == 0:
            n, e = n // p, e + 1
        if e:
            odd = {d * p ** k: flag or k % 2 == 1 for d, flag in odd.items() for k in range(e + 1)}
        p += 1
    return sum(not flag for flag in odd.values())
