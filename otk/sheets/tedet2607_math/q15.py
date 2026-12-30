"""ข้อ 15 — (4x + 1)(2x + 9): 1 + 4 + 27 = 32.

``check`` searches a, b and c; m is the 5."""
PARAMS = {'m': 5}
ANSWER = 32
VARIANTS = [{'m': 6}]


def solve(m=5):
    return (m - 4) + 2 * 2 + 3 * (m + 4)


def check(m=5):
    return next(a + 2 * b + 3 * c for a in range(-20, 21) for b in range(1, 9) for c in range(-20, 21)
                if all((3 * x + m) ** 2 - (x - 4) ** 2 == (4 * x + a) * (b * x + c) for x in (0, 1, 2)))

