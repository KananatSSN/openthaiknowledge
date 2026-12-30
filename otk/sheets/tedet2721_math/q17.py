"""ข้อ 17 — The circles cover 180 cm², so C = 36.

``check`` tries B; s is A + B."""
PARAMS = {'s': 144}
ANSWER = 24
VARIANTS = [{'s': 150}]


def solve(s=144):
    return (15 * 30 * 2 // 5 - s) * 2 // 3


def check(s=144):
    return next(b for b in range(2, s, 2) if (s - b) + b + b // 2 * 3 == 450 - 270)

