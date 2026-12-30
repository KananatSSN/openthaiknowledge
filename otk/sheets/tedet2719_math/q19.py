"""ข้อ 19 — 180 girls and 315 boys.

``check`` tries the number of girls; g is the number on the field."""
PARAMS = {'g': 60}
ANSWER = 495
VARIANTS = [{'g': 40}]


def solve(g=60):
    girls = 3 * g
    return girls + girls * 7 // 4


def check(g=60):
    girls = next(n for n in range(1, 2000) if n == g + g + g)
    boys = next(n for n in range(1, 4000) if 4 * n == 7 * girls)
    return girls + boys

