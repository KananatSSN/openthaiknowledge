"""ข้อ 37 — x ≤ 9, so A = {1, 3, 5, 7, 9}, B = {1, 3} and the difference is 2.

11 + 3x ≥ 5x − c. ``check`` starts from the odd squares."""
import math

PARAMS = {'c': 7}
ANSWER = 2
VARIANTS = [{'c': 20}, {'c': 45}, {'c': 90}]


def solve(c=7):
    A = [x for x in range(1, 200, 2) if 11 + 3 * x >= 5 * x - c]
    B = [math.isqrt(x) for x in A if math.isqrt(x) ** 2 == x]
    return B[-1] - B[0]


def check(c=7):
    y = 1
    while 2 * (y + 2) ** 2 <= 11 + c:
        y += 2
    return y - 1
