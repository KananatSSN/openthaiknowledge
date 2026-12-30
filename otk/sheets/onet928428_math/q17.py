"""ข้อ 17 — Subtracting gives 7y = 7, so (a, b) = (1, 1) and 4a − 3b = 1, not 2. The answer is the option number.

``check`` searches the solution; c is the 2 in option 3."""
PARAMS = {'c': 2}
ANSWER = 3
VARIANTS = [{'c': 1}]


def solve(c=2):
    b = (10 - 3) / 7
    a = (10 - 4 * b) / 6
    return next((k for k, (u, v) in enumerate(((5 * a, 5), (b, 1), (4 * a - 3 * b, c), (3 * a + 3 * b, 6)), 1) if abs(u - v) > 1e-9), None)


def check(c=2):
    a, b = next((x, y) for x in range(-9, 10) for y in range(-9, 10) if 6 * x + 4 * y == 10 and 6 * x - 3 * y == 3)
    bad = [k for k, ok in enumerate((2 * a + 3 * a == 5, 3 * b - 2 * b == 1, 4 * a - 3 * b == c, 3 * a + 3 * b == 6), 1) if not ok]
    return bad[0] if bad else None

