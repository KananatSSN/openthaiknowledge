"""ข้อ 23 — The pattern repeats after 12 squares and 8 columns.

``check`` draws the path square by square; n is the number of the square."""
PARAMS = {'n': 50}
ANSWER = 334
VARIANTS = [{'n': 45}]


def solve(n=50):
    one = [(3, 1), (3, 2), (2, 2), (2, 3), (1, 3), (1, 4), (1, 5), (1, 6), (1, 7), (2, 7), (2, 8), (3, 8)]
    r, c = one[(n - 1) % 12]
    return 100 * r + c + 8 * ((n - 1) // 12)


def check(n=50):
    r, c, way = 3, 1, -1
    left = 1
    for _ in range(n - 1):
        if left:
            c, left = c + 1, left - 1
        else:
            r += way
            left = {1: 4, 2: 1, 3: 2}[r]
            if r in (1, 3):
                way = -way
    return int(f'{r}{c:02d}')

