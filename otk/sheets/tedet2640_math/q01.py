"""ข้อ 1 — 2,000 − 1,400.

``check`` pours pot by pot; c is the 600 ml."""
PARAMS = {'c': 600}
ANSWER = 600
VARIANTS = [{'c': 550}]


def solve(c=600):
    return 2000 - 350 - 450 - c


def check(c=600):
    left = 2 * 1000
    for v in (350, 450, c):
        left -= v
    return left

