"""ข้อ 2 — The black part goes back, the star goes on. The answer is the option number.

``check`` works with angles; o lists the places of the black part and the star, clockwise from the top."""
PARAMS = {'o': [(5, 2), (0, 5), (1, 5), (0, 3), (4, 0)]}
ANSWER = 2
VARIANTS = [{'o': [(0, 5), (1, 5), (0, 3), (4, 0), (5, 2)]}]


def solve(o=[(5, 2), (0, 5), (1, 5), (0, 3), (4, 0)]):
    black, star = (4, 3, 2, 1), (1, 2, 3, 4)
    return o.index(((black[-1] + black[1] - black[0]) % 6, (star[-1] + star[1] - star[0]) % 6)) + 1


def check(o=[(5, 2), (0, 5), (1, 5), (0, 3), (4, 0)]):
    a, b = 240, 60
    for _ in range(4):
        a, b = (a - 60) % 360, (b + 60) % 360
    return next(k for k, (x, y) in enumerate(o, 1) if (60 * x, 60 * y) == (a, b))

