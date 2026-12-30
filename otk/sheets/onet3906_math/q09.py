"""ข้อ 9 — 12 · 2³ = 96.

``check`` doubles the sides of boxes of this size; v is the 12."""
PARAMS = {'v': 12}
ANSWER = 96
VARIANTS = [{'v': 30}]


def solve(v=12):
    return 8 * v


def check(v=12):
    big = {2 * a * 2 * b * 2 * (v // (a * b)) for a in range(1, v + 1) for b in range(1, v + 1) if v % (a * b) == 0}
    return big.pop() if len(big) == 1 else None

