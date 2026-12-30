"""ข้อ 12 — x = −2 gives A = 1 and B = 7.

``check`` searches the integers; c is the 6."""
PARAMS = {'c': 6}
ANSWER = 8
VARIANTS = [{'c': 10}]


def solve(c=6):
    return 1 + (8 + c) // 2


def check(c=6):
    A = next(a for a in range(-50, 51) if 4 - 2 * a - 2 == 0)
    B = next(b for b in range(-50, 51) if 2 * 4 - 2 * b + c == 0)
    return A + B

