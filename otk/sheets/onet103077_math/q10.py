"""ข้อ 10 — The circle is 88 long, so the other side is 44 − 25 = 19 and the area 475.

``check`` tries the side; s is the 25."""
PARAMS = {'s': 25}
ANSWER = 475
VARIANTS = [{'s': 30}]


def solve(s=25):
    return s * (44 - s)


def check(s=25):
    round_ = 22 * 28 // 7
    return next(s * k for k in range(1, 100) if 2 * (s + k) == round_)

