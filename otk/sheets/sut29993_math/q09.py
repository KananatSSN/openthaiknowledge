"""ข้อ 9 — √(x² + 4)/(x² − c²) (c = 3) ที่ x → c: the numerator is positive and x² − c² changes from
negative to positive, so the right limit is +∞ and the left −∞ (option 3). The answer is (sign of the right
limit, sign of the left limit) = (1, −1). ``check`` evaluates on each side.
"""

import math

PARAMS = {"c": 3.0, "k": 4.0}
ANSWER = (1, -1)
VARIANTS = [{"c": 1.0}, {"k": 9.0}, {"c": -2.0}]


def solve(c=3.0, k=4.0):
    s = 1 if c > 0 else -1  # d/dx (x² − c²) = 2c at x = c
    return (s, -s)


def check(c=3.0, k=4.0):
    def f(x):
        return math.sqrt(x * x + k) / (x * x - c * c)

    right, left = f(c + 1e-9), f(c - 1e-9)
    assert abs(right) > 1e6 and abs(left) > 1e6
    return (1 if right > 0 else -1, 1 if left > 0 else -1)
