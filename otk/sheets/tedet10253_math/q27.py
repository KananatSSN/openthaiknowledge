"""ข้อ 27 — 12 lines in each direction.

``check`` adds the points line by line; n is the number of the picture."""
PARAMS = {'n': 23}
ANSWER = 144
VARIANTS = [{'n': 21}]


def solve(n=23):
    return (n + 1) // 2 * ((n + 2) // 2)


def check(n=23):
    a, b, points = 1, 1, 1
    for k in range(2, n + 1):
        if k % 2 == 0:
            b, points = b + 1, points + a
        else:
            a, points = a + 1, points + b
    return points

