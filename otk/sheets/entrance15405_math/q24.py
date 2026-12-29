"""ข้อ 24 — f(u) = u − 2, so f⁻¹(2) = 4.

``check`` searches for x."""
PARAMS = {'v': 2}
ANSWER = 4
VARIANTS = [{'v': 0}]


def solve(v=2):
    return v + 2


def check(v=2):
    x = next(k / 4 for k in range(-100, 101) if k / 8 - 1 == v)
    return x / 2 + 1
