"""ข้อ 24 — The first digit is 2 or 3 and the others 3 · 2: 12.

``check`` lists the numbers; top is the 400."""
from itertools import permutations

PARAMS = {'top': 400}
ANSWER = 12
VARIANTS = [{'top': 500}]


def solve(top=400):
    return (top // 100 - 2) * 3 * 2


def check(top=400):
    return sum(200 < 100 * a + 10 * b + c < top for a, b, c in permutations((1, 2, 3, 4), 3))

