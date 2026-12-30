"""ข้อ 14 — 102 sides of 2 cm.

``check`` builds the row; n is the number of squares."""
PARAMS = {'n': 50}
ANSWER = 204
VARIANTS = [{'n': 40}]


def solve(n=50):
    return (2 * n + 2) * 2


def check(n=50):
    at, squares = (0, 0), set()
    for k in range(n):
        squares.add(at)
        at = (at[0] + (k % 2 == 0), at[1] - (k % 2 == 1))
    border = sum((x + a, y + b) not in squares for x, y in squares for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))
    return 2 * border

