"""ข้อ 1 — 16 parts of 20 people; 9 − 7 = 2 parts are 40.

``check`` tries the numbers; n is the 320."""
PARAMS = {'n': 320}
ANSWER = 40
VARIANTS = [{'n': 400}]


def solve(n=320):
    return n // 8


def check(n=320):
    return next(w - m for m in range(1, n) for w in (n - m,) if 9 * m == 7 * w)

