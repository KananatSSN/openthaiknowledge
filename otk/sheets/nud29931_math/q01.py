"""ข้อ 1 — three numbers with HCF 9 and quotients 6, 7, 9 are 54, 63, 81; their LCM is 9·lcm(6, 7, 9) = 9·126 = 1134 (option 4).

The answer is the LCM. ``check`` counts up multiples of the largest.
"""

from math import lcm

PARAMS = {"g": 9, "q": (6, 7, 9)}
ANSWER = 1134
VARIANTS = [{"g": 4}, {"q": (2, 3, 5)}, {"g": 6, "q": (4, 6, 9)}]


def solve(g=9, q=(6, 7, 9)):
    return g * lcm(*q)


def check(g=9, q=(6, 7, 9)):
    nums = [g * k for k in q]
    m = max(nums)
    while any(m % n for n in nums):
        m += max(nums)
    return m
