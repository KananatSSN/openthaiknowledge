"""ข้อ 10 — The centre is (20, −23) with r² = 2563; I, T and M are farther away and C is the centre: three points outside.

``check`` puts the points into the equation; c is the 1634."""
PARAMS = {'c': 1634}
ANSWER = 3
VARIANTS = [{'c': 7100}]


def solve(c=1634):
    r2 = c + 400 + 529
    return sum((x - 20) ** 2 + (y + 23) ** 2 > r2 for x, y in ((25, 66), (-25, 66), (-20, 23), (20, -23)))


def check(c=1634):
    return sum(x * x + y * y - 40 * x + 46 * y - c > 0 for x, y in ((25, 66), (-25, 66), (-20, 23), (20, -23)))
