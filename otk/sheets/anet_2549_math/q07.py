"""ข้อ 7 — sin(A + B) = (2 + 3)/(√5·√10) = 1/√2.

``p`` and ``q`` are the 2 and 3. ``check`` adds the angles."""
import math

PARAMS = {'p': 2, 'q': 3}
ANSWER = 1 / math.sqrt(2)
VARIANTS = [{'p': 1}, {'q': -2}, {'p': 7, 'q': 1}]


def solve(p, q):
    return (p + q) / math.sqrt((1 + p * p) * (1 + q * q))


def check(p, q):
    return math.sin(math.atan(p) + math.atan(q))
