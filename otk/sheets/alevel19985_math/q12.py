"""ข้อ 12 — |z − (−1 + 3i)| < 4 is the inside of the circle with centre (−1, 3) and radius 4, cut to the left of x = 2.

The answer is (centre x, centre y, radius, line x). ``check`` reads them from the grid points that fit."""

PARAMS = {'shift': (1, -3), 'radius': 4, 'line': 2}
ANSWER = (-1, 3, 4, 2)
VARIANTS = [{'shift': (-2, 1)}, {'radius': 5}, {'shift': (3, 4), 'line': -1}]


def solve(shift=(1, -3), radius=4, line=2):
    return (-shift[0], -shift[1], radius, line)


def check(shift=(1, -3), radius=4, line=2):
    grid = [complex(x, y) for x in range(-15, 16) for y in range(-15, 16)]
    disc = [z for z in grid if abs(z + complex(*shift)) < radius]
    xs, ys = {z.real for z in disc}, {z.imag for z in disc}
    cut = [z for z in disc if z.real < line]
    assert 0 < len(cut) < len(disc)
    return ((min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2, (max(ys) - min(ys)) / 2 + 1,
            max(z.real for z in cut) + 1)
