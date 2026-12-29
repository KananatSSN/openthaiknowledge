"""ข้อ 4 — 166 + 100 − 33.

``check`` tests each number."""
PARAMS = {'top': 500}
ANSWER = 233
VARIANTS = [{'top': 400}, {'top': 100}]


def solve(top=500):
    return top // 3 + top // 5 - top // 15


def check(top=500):
    return sum(x % 3 == 0 or x % 5 == 0 for x in range(1, top + 1))
