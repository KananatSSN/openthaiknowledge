"""ข้อ 5 — (10√2 − 6√3)/(√3 + 6√2) = (138 − 46√6)/69 = 2 − 2√6/3, which is (2√3/3)(√3 − √2).

``check`` puts the numbers in."""
from math import sqrt

PARAMS = {'n': 243}                             # √243
ANSWER = 2 * sqrt(3) / 3 * (sqrt(3) - sqrt(2))
VARIANTS = [{'n': 75}]


def solve(n=243):
    k = 3 - sqrt(n / 3)                         # (10√2 + k√3)(6√2 − √3)/69
    return (120 - 3 * k + (6 * k - 10) * sqrt(6)) / 69


def check(n=243):
    return ((sqrt(32) - sqrt(n)) + (sqrt(72) + sqrt(27))) / ((sqrt(12) + 3 * sqrt(8)) - (sqrt(75) - sqrt(48)))
