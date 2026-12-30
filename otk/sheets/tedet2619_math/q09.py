"""ข้อ 9 — Five times two steps.

``check`` walks two steps at a time; n is the 10 steps."""
PARAMS = {'n': 10}
ANSWER = 5
VARIANTS = [{'n': 14}]


def solve(n=10):
    return n * 100 // 2 // 100


def check(n=10):
    cm = 0
    for _ in range(0, n, 2):
        cm += 100
    return cm // 100

