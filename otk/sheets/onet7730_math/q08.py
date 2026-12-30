"""ข้อ 8 — 200 VIP and 130 ordinary tickets: the difference is 70.

``check`` tries the numbers; s is the 530000."""
PARAMS = {'s': 530000}
ANSWER = 70
VARIANTS = [{'s': 520000}]


def solve(s=530000):
    v = s // 1000 - 330
    return abs(330 - 2 * v)


def check(s=530000):
    return next(abs(330 - v - v) for v in range(331) if 1000 * (330 - v) + 2000 * v == s)

