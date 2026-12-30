"""ข้อ 29 — Squares end in 0, 1, 4, 5, 6, 9 and leave 0, 1, 4 or 7 with 9 and squares with 1000; only 5729581636 = 75694² is a square.

``check`` takes whole square roots; numbers are the six numbers."""
from math import isqrt

PARAMS = {'numbers': (8344572651, 7955896032, 1695032253, 4906358264, 1782570645, 5729581636)}
ANSWER = 1
VARIANTS = [{'numbers': (3196944, 6431296, 14326225, 431490910)}]


def solve(numbers=(8344572651, 7955896032, 1695032253, 4906358264, 1782570645, 5729581636)):
    return sum(all(n % m in {k * k % m for k in range(m)} for m in (1000, 9, 7, 11, 13, 17, 19, 23, 29, 31, 37)) for n in numbers)


def check(numbers=(8344572651, 7955896032, 1695032253, 4906358264, 1782570645, 5729581636)):
    return sum(isqrt(n) ** 2 == n for n in numbers)

