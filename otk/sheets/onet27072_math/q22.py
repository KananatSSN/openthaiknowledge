"""ข้อ 22 — The width is 2 · 800/50 = 32 and the length 32 · 5/2 = 80.

``check`` tries the widths; s is the 800."""
PARAMS = {'s': 800}
ANSWER = 80
VARIANTS = [{'s': 1000}]


def solve(s=800):
    return s / 10


def check(s=800):
    w = next(k for k in range(1, 1000) if k * 50 == 2 * s)
    return w / 2 * 5

