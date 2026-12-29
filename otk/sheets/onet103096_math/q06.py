"""ข้อ 6 — A = 60° and B = 30°, so a/b = tan 60° = √3.

``times`` is the 2 of A = 2B; the answer is a/b. ``check`` uses the sines of both angles."""
import math

PARAMS = {'times': 2}
ANSWER = math.sqrt(3)
VARIANTS = [{'times': 1}, {'times': 5}, {'times': 3}]


def solve(times=2):
    return math.tan(math.radians(90 * times / (times + 1)))


def check(times=2):
    b = 90 / (times + 1)
    return math.sin(math.radians(times * b)) / math.sin(math.radians(b))
