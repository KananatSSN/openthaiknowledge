"""ข้อ 25 — d_E(A, B) = d_T(A, B) exactly when B is level with A or straight above or below it, so B is on x = 1 or y = 5 within the square
|x|, |y| ≤ 50: the farthest is (1, −50), d_T = 55.

The answer is the largest d_T. ``check`` tries every whole point of the square.
"""

import math

PARAMS = {"A": (1, 5), "R": 50}
ANSWER = 55
VARIANTS = [{"A": (0, 0)}, {"A": (-7, 3)}, {"R": 10}]


def solve(A=(1, 5), R=50):
    return max(R + abs(A[0]), R + abs(A[1]))


def check(A=(1, 5), R=50):
    best = 0
    for x in range(-R, R + 1):
        for y in range(-R, R + 1):
            dt = abs(x - A[0]) + abs(y - A[1])
            if math.isclose(math.hypot(x - A[0], y - A[1]), dt):
                best = max(best, dt)
    return best
