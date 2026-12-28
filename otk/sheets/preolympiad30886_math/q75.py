"""ข้อ 75 — r = 4, C = (2√2, 2√2), D = (2√2 + 4, 2√2), so OD² = 32 + 16√2.

The half-disc has area kπ. ``check`` uses the cosine rule with ∠OCD = 135°."""
import math

PARAMS = {'k': 8, 'cd': 4}
ANSWER = math.sqrt(32 + 16 * math.sqrt(2))
VARIANTS = [{'cd': 6}, {'k': 2}, {'k': 18, 'cd': 5}]


def solve(k=8, cd=4):
    h = math.sqrt(2 * k) / math.sqrt(2)
    return math.hypot(h + cd, h)


def check(k=8, cd=4):
    r = math.sqrt(2 * k)
    return math.sqrt(r * r + cd * cd - 2 * r * cd * math.cos(math.radians(135)))
