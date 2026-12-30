"""ข้อ 12 — A square with sides of 30 cm.

``check`` tries the side; p is the perimeter."""
PARAMS = {'p': 120}
ANSWER = 900
VARIANTS = [{'p': 100}]


def solve(p=120):
    return (p // 4) ** 2


def check(p=120):
    return next(s * s for s in range(1, p) if s + s + s + s == p)

