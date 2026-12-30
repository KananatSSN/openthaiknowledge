"""ข้อ 15 — 8 · 3 + 7 · 9.

``check`` adds layer by layer; n is the number of layers."""
PARAMS = {'n': 15}
ANSWER = 87
VARIANTS = [{'n': 14}]


def solve(n=15):
    return (n + 1) // 2 * 3 + n // 2 * 9


def check(n=15):
    return sum((3, 9)[k % 2] for k in range(n))

