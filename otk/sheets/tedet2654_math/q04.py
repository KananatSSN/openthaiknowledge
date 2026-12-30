"""ข้อ 4 — 3 · 11 + 24.

``check`` tests every place of the table; s is the 57."""
PARAMS = {'s': 57}
ANSWER = 11
VARIANTS = [{'s': 48}]


def solve(s=57):
    return (s - 8 - 16) // 3


def check(s=57):
    t = [list(range(7 * r + 1, 7 * r + 8)) for r in range(4)]
    assert t[0][0] + t[1][1] + t[2][2] == 27
    return next(t[r][c] for r in range(2) for c in range(5) if t[r][c] + t[r + 1][c + 1] + t[r + 2][c + 2] == s)

