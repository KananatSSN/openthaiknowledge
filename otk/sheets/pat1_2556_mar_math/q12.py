"""ข้อ 12 — x > 1, so 2/(x − 1) ≥ x and x² − x − 2 ≤ 0: A = (1, 2]. The first set is [−3, 1], the second |2x + 5| > 9 is x > 2 or x < −7,
the third [−8, 2] and the fourth x > 3: only the third holds A.

2 is ``k`` in 2/(x − 1). The answer lists the choices that contain A. ``check`` samples A from the printed logarithm."""
import math

PARAMS = {'k': 2}
ANSWER = (3,)
VARIANTS = [{'k': 6}, {'k': 1}, {'k': 0.5}]


def solve(k):
    top = (1 + math.sqrt(1 + 4 * k)) / 2                 # A = (1, top], top > 1
    return (3,) if top <= 2 else ()


def check(k):
    xs = [1 + j / 500 for j in range(1, 5000)]
    A = [x for x in xs if math.log(k / (x - 1)) / math.log(x) >= 1 - 1e-12]
    A += [x / 100 for x in range(1, 100) if k / (x / 100 - 1) > 0]              # none: the number must be positive
    tests = (lambda x: abs(abs(x * x + 2 * x - 3) - (3 - 2 * x - x * x)) < 1e-12, lambda x: abs(2 * x + 5) > 9,
             lambda x: 0 <= abs(x + 3) <= 5, lambda x: x ** 3 > 3 * x * x)
    return tuple(i for i, t in enumerate(tests, 1) if all(t(x) for x in A))
