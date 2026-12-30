"""ข้อ 9 — gcd(1575, 2250).

``check`` tries the sides; w is the width in cm."""
from math import gcd

PARAMS = {'w': 1575}
ANSWER = 225
VARIANTS = [{'w': 1500}]


def solve(w=1575):
    return gcd(w, 2250)


def check(w=1575):
    return max(s for s in range(1, w + 1) if w % s == 0 and 2250 % s == 0)

