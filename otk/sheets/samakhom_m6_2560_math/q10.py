"""ข้อ 10 — for a = 1 the numbers go 1, 0, 1, 0, …, so there is no limit.

``a`` is the 1; for a > 1 the limit solves x² + x = a. ``check`` follows the sequence."""
import math

PARAMS = {'a': 1}
ANSWER = 'ไม่มีค่า'
VARIANTS = [{'a': 2}, {'a': 1.5}, {'a': 6}]


def solve(a):
    return 'ไม่มีค่า' if a == 1 else (math.sqrt(1 + 4 * a) - 1) / 2


def check(a):
    x = math.sqrt(a)
    for _ in range(5000):
        x = math.sqrt(a - x)
    return x if abs(math.sqrt(a - x) - x) < 1e-9 else 'ไม่มีค่า'
