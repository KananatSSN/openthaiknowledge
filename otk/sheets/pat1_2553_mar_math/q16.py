"""ข้อ 16 — 0, i, −1 + i, −i, −1 + i, …: from z₃ on, odd terms are −1 + i, so |z₁₁₁| = √2.

111 is ``n``. ``check`` runs the rule with whole numbers."""
import math

PARAMS = {'n': 111}
ANSWER = math.sqrt(2)
VARIANTS = [{'n': 2}, {'n': 110}, {'n': 1}]


def solve(n):
    return 0 if n == 1 else math.sqrt(2) if n % 2 else 1


def check(n):
    x = y = 0
    for _ in range(n - 1):
        x, y = x * x - y * y, 2 * x * y + 1
    return math.hypot(x, y)
