"""ข้อ 7 — AB : (AB + 1) = 3 : 4.5 gives 2 cm, that is 2 km.

``check`` tries the widths in millimetres; d is the 1."""
PARAMS = {'d': 1}
ANSWER = 2
VARIANTS = [{'d': 1.5}]


def solve(d=1):
    return 3 * d / 1.5


def check(d=1):
    return next(k / 10 for k in range(1, 1000) if abs(4.5 * k - 3 * (k + 10 * d)) < 1e-9)

