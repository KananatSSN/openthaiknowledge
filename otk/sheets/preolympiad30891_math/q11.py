"""ข้อ 11 — a² + b² = 2 forces a² = b² = 1, so 2a²b² = 2.

a² + b² = s with one way to split s into squares. ``check`` searches the integers."""
import math

PARAMS = {'s': 2}
ANSWER = 2
VARIANTS = [{'s': 5}, {'s': 8}, {'s': 13}]


def solve(s=2):
    a2 = next(k * k for k in range(1, s) if math.isqrt(s - k * k) ** 2 == s - k * k)
    return 2 * a2 * (s - a2)


def check(s=2):
    values = {2 * a * a * b * b for a in range(-s, s + 1) for b in range(-s, s + 1) if a * a + b * b == s}
    assert len(values) == 1
    return values.pop()
