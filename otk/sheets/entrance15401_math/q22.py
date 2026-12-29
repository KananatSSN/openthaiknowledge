"""ข้อ 22 — The vertex is (0, 2) and p = 2: (y − 2)² = 8x, y² − 4y − 8x + 4 = 0, which is not listed.

``check`` tests points at equal distances from the focus and the directrix."""
PARAMS = {'k': 2}                               # the focus (2, k)
ANSWER = '5'
VARIANTS = [{'k': 0}]


def solve(k=2):
    return '1' if k == 0 else '5'


def check(k=2):
    P = [((y - k) ** 2 / 8, y) for y in (-6, -2, 0, 1, 4, 10)]
    if any(abs((x + 2) ** 2 - (x - 2) ** 2 - (y - k) ** 2) > 1e-9 for x, y in P):
        return None
    F = (lambda x, y: y * y - 8 * x, lambda x, y: x - 8 * y * y, lambda x, y: y * y - 4 * y + 8 * x + 8, lambda x, y: y * y - 4 * y - 8 * x + 8)
    return ', '.join(str(i) for i, f in enumerate(F, 1) if all(abs(f(x, y)) < 1e-9 for x, y in P)) or '5'
