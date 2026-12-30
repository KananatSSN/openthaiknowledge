"""ข้อ 2 — 16 is a square, 14 and 15 are not, so the exponents of 14 and 15 must be even: 14¹⁴ · 15¹⁶ · 16¹⁵.

``check`` takes whole square roots; bases are the three bases."""
from math import isqrt

PARAMS = {'bases': (14, 15, 16)}
ANSWER = (2,)
VARIANTS = [{'bases': (16, 15, 14)}]
EXPONENTS = ((14, 15, 16), (14, 16, 15), (15, 14, 16), (15, 16, 14), (16, 15, 14))


def solve(bases=(14, 15, 16)):
    good = []
    for k, e in enumerate(EXPONENTS, 1):
        total = {}
        for b, n in zip(bases, e):
            for p in (2, 3, 5, 7, 11, 13):
                while b % p == 0:
                    b, total[p] = b // p, total.get(p, 0) + n
        if all(v % 2 == 0 for v in total.values()):
            good.append(k)
    return tuple(good)


def check(bases=(14, 15, 16)):
    good = []
    for k, (x, y, z) in enumerate(EXPONENTS, 1):
        n = bases[0] ** x * bases[1] ** y * bases[2] ** z
        if isqrt(n) ** 2 == n:
            good.append(k)
    return tuple(good)

