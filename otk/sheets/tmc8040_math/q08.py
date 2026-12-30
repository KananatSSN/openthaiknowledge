"""ข้อ 8 — A square that ends in 0 ends in 00, so 43139290 is not a square; the others are 1798², 2546², 3775², 5331².

``check`` takes whole square roots; last is the last number."""
from math import isqrt

PARAMS = {'last': 43139290}
ANSWER = (43139290,)
VARIANTS = [{'last': 43139291}]


def solve(last=43139290):
    # squares end in 0, 1, 4, 5, 6, 9; the root found by Newton steps
    out = []
    for n in (3232804, 6482116, 14250625, 28419561, last):
        r = n
        while r * r > n:
            r = (r + n // r) // 2
        if r * r != n:
            out.append(n)
    return tuple(out)


def check(last=43139290):
    return tuple(n for n in (3232804, 6482116, 14250625, 28419561, last) if isqrt(n) ** 2 != n)
