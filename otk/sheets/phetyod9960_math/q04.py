"""ข้อ 4 — x = 2k with k ≤ 75 and 5 ∤ k: 75 − 15 = 60.

``check`` counts with the gcd."""
from math import gcd

PARAMS = {'top': 150}
ANSWER = 60
VARIANTS = [{'top': 200}]


def solve(top=150):
    return top // 2 - top // 10


def check(top=150):
    return sum(gcd(x, 50) == 2 for x in range(1, top + 1))
