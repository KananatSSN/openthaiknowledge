"""ข้อ 29 — sin ∠BPC = 1/2, so ∠ABP = 30° and ∠APB = 75°.

``check`` measures the angle with coordinates; s is the square of AD."""
from cmath import phase
from math import asin, degrees, sqrt

PARAMS = {'s': 4}
ANSWER = 75
TOL = 1e-06
VARIANTS = [{'s': 12}]


def solve(s=4):
    beta = degrees(asin(sqrt(s) / 4))            # ∠BPC = ∠ABP
    return round(180 - beta - (180 - beta) / 2, 6)


def check(s=4):
    d = sqrt(s)
    x = sqrt(16 - s)                             # CP
    A, P, D = complex(0, 4), complex(d, x), complex(d, 4)
    return round(degrees(abs(phase((A - P) / (D - P)))), 6)

