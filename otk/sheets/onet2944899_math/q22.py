"""ข้อ 22 — 300/(10 · 2) = 15.

``check`` tries the lengths; v is the 300."""
PARAMS = {'v': 300}
ANSWER = 15
VARIANTS = [{'v': 360}]


def solve(v=300):
    return v // 20


def check(v=300):
    return next(n for n in range(1, 100) if 10 * n * 2 == v)

