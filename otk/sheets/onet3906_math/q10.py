"""ข้อ 10 — The four outlines make 80; the common side takes 8 away and the overlaps 8 and 14: 50.

``check`` puts the squares on a grid and counts the sides; d is the depth of the large overlap."""
PARAMS = {'d': 3}
ANSWER = 50
VARIANTS = [{'d': 2}]


def solve(d=3):
    return 80 - 2 * 4 - 2 * (2 + 2) - 2 * (4 + d)


def check(d=3):
    def square(x, y, a):
        return {(i, j) for i in range(x, x + a) for j in range(y, y + a)}
    cells = square(2, 0, 4) | square(6, 0, 6) | square(0, -2, 4) | square(8, d - 6, 6)
    return sum((x + a, y + b) not in cells for x, y in cells for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))

