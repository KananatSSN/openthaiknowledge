"""ข้อ 1 — 8642³ = 8 · 4321³ = 645420545288, so y = 5.

``check`` multiplies directly; n is the 4321."""
PARAMS = {'n': 4321}
ANSWER = 5
VARIANTS = [{'n': 4322}]


def solve(n=4321):
    return 8 * n ** 3 // 1000 % 10


def check(n=4321):
    return int(str((2 * n) * (2 * n) * (2 * n))[-4])

