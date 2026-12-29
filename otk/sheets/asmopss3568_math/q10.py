"""ข้อ 10 — D_f = [−8, (−3 − √13)/2) ∪ ((−3 + √13)/2, 2) and R_g = (−∞, 1]: the integers −8, −7, −6, −5, −4 and 1.

``check`` tests the integers one at a time."""
from math import ceil, floor, sqrt

PARAMS = {'k': 8}                               # √(x + k)/x
ANSWER = 6
VARIANTS = [{'k': 6}]


def solve(k=8):
    low = floor((-3 - sqrt(13)) / 2)            # irrational ends
    high = ceil((-3 + sqrt(13)) / 2)
    return (low + k + 1) + (1 - high + 1)


def check(k=8):
    n = 0
    for z in range(-50, 51):
        in_domain = z * z + 3 * z - 1 > 0 and 2 - z > 0 and z + k >= 0 and z != 0
        in_range = 2 - z >= 1                   # 3ˣ = 2 − z with x ≥ 0
        n += in_domain and in_range
    return n
