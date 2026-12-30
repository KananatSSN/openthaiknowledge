"""ข้อ 17 — −4a + 3b = 7 and 2a − b = 5 give 11 and 17.

``check`` searches the integers; p is the 7."""
PARAMS = {'p': 7}
ANSWER = 28
VARIANTS = [{'p': 9}]


def solve(p=7):
    a = (p + 15) // 2
    return a + 2 * a - 5


def check(p=7):
    return next(a + b for a in range(-60, 61) for b in range(-60, 61) if 3 * b - 4 * a == p and 2 * a - b == 5)

