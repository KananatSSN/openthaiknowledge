"""ข้อ 10 — A = 60 · 90/36 = 150.

``check`` finds the sides; b is the 90."""
PARAMS = {'b': 90}
ANSWER = 150
VARIANTS = [{'b': 108}]


def solve(b=90):
    return 60 * b // 36


def check(b=90):
    side = next(k for k in range(1, 50) if k * k == 36)
    return (b // side) * (60 // side)

