"""ข้อ 20 — 3 ≤ x ≤ 7, so the least integer is 3. No option fits (−2, −5, 4, 6).

4 is the least option that satisfies |x − 5| ≤ 2. |x − h| ≤ r. ``check`` scans the integers."""
import math

PARAMS = {'h': 5, 'r': 2}
ANSWER = 3
VARIANTS = [{'r': 6}, {'h': -4}, {'h': 1, 'r': 2.5}]


def solve(h=5, r=2):
    return math.ceil(h - r)


def check(h=5, r=2):
    return next(x for x in range(-100, 101) if abs(x - h) <= r)
