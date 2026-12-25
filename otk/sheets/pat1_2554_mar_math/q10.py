"""ข้อ 10 — with u = √(log₃ x − 1): 3u² − 2u − 1 < 0, 0 ≤ u < 1, so 3 ≤ x < 9, inside (2, 9) only.

4 is ``c``. The answer lists the intervals that hold the whole set. ``check`` samples x."""
import math

PARAMS = {'c': 4}
ANSWER = (4,)
VARIANTS = [{'c': 3}, {'c': 2}, {'c': 8}]
CHOICES = ((0, 3), (1, 4), (2, 5), (2, 9))


def solve(c):
    d = 1 + 3 * (c - 3)
    if d <= 0:
        return (1, 2, 3, 4)                               # no solution: the empty set is in every interval
    top = 3 ** (1 + ((1 + math.sqrt(d)) / 3) ** 2)
    return tuple(i for i, (a, b) in enumerate(CHOICES, 1) if a < 3 and top <= b + 1e-9)


def check(c):
    S = []
    for k in range(1, 10000):
        x = k / 100
        t = math.log(x) / math.log(3) - 1
        if x == 3:
            t = 0.0
        if t >= 0 and 2 * math.sqrt(t) - math.log(x ** 3, 3) + c > 1e-9:
            S.append(x)
    return tuple(i for i, (a, b) in enumerate(CHOICES, 1) if all(a < x < b for x in S))
