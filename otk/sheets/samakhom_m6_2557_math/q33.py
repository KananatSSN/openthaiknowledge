"""ข้อ 33 — the angles pair up as θ and 90° − θ, and in each pair the tops add to cot 22.5° = 1 + √2 times the bottoms.

``n`` is the 90 angles, spread evenly between 0° and 90°. ``check`` adds the roots."""
import math

PARAMS = {'n': 90}
ANSWER = 1 + math.sqrt(2)
VARIANTS = [{'n': 1}, {'n': 7}, {'n': 40}]


def solve(n):
    # with a = cos 2t the partner is a = sin 2t: √(1 + a) is √2 cos t and √2 cos(45° − t), √(1 − a) is √2 sin t and √2 sin(45° − t)
    return 1 / math.tan(math.pi / 8)


def check(n):
    A = [1 / math.sqrt(1 + math.sqrt(math.tan((2 * k - 1) * math.pi / (4 * n)))) for k in range(1, n + 1)]
    return sum(math.sqrt(1 + a) for a in A) / sum(math.sqrt(1 - a) for a in A)
