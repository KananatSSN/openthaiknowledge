"""ข้อ 19 — The point is (5, −3), and 10 + 9 = 19. The answer is the option number.

``check`` searches the point; d is the 8."""
PARAMS = {'d': 8}
ANSWER = 4
VARIANTS = [{'d': 4}]


def solve(d=8):
    x, y = (2 + d) / 2, (2 - d) / 2
    good = [k for k, ok in enumerate((2 * x + y == 5, x - 2 * y == 7, 3 * x + 2 * y == 11, 2 * x - 3 * y == 19), 1) if ok]
    return good[0] if len(good) == 1 else tuple(good)


def check(d=8):
    x, y = next((a, b) for a in range(-20, 21) for b in range(-20, 21) if a + b == 2 and a - b == d)
    good = [k for k, (a, b, c) in enumerate(((2, 1, 5), (1, -2, 7), (3, 2, 11), (2, -3, 19)), 1) if a * x + b * y == c]
    return good[0] if len(good) == 1 else tuple(good)

