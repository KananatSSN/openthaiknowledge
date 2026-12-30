"""ข้อ 19 — 10 · 10 · 3 · 12 = 3600.

``check`` adds tray by tray; n is the 12."""
PARAMS = {'n': 12}
ANSWER = 3600
VARIANTS = [{'n': 15}]


def solve(n=12):
    return 300 * n


def check(n=12):
    v = 0
    for _ in range(n):
        v += 10 * 10 * 3
    return v

