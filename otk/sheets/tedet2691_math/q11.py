"""ข้อ 11 — (180 − 36) ÷ 2.

``check`` tries the angles; c is the angle C."""
PARAMS = {'c': 36}
ANSWER = 72
VARIANTS = [{'c': 50}]


def solve(c=36):
    return (180 - c) // 2


def check(c=36):
    return next(b for b in range(1, 90) if b + b + c == 180)

