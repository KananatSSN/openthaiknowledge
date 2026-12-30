"""ข้อ 7 — 6697742 ends in 2, so 669774200 is not a square; the others are 25570², 25650², 25740², 25910².

``check`` takes whole square roots; last is the last number."""
from math import isqrt

PARAMS = {'last': 671328100}
ANSWER = (669774200,)
VARIANTS = [{'last': 671328200}]


def solve(last=671328100):
    return tuple(n for n in (653824900, 657922500, 662547600, 669774200, last)
                 if not any((10 * k) ** 2 == n for k in range(2550, 2600)))


def check(last=671328100):
    return tuple(n for n in (653824900, 657922500, 662547600, 669774200, last) if isqrt(n) ** 2 != n)
