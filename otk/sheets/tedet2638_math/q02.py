"""ข้อ 2 — The parallelogram and the right triangle.

``check`` compares the corners on both sides of the axis; k lists the figures."""
PARAMS = {'k': (0, 1, 2, 3, 4, 5)}
ANSWER = 2
VARIANTS = [{'k': (0, 1, 2, 4, 5)}]


# corners of the figures and the drawn axes (a point and a direction)
DRAWN = (
    (((0, 0), (6, 0), (6, 4), (0, 4)), (((3, 2), (0, 1)), ((3, 2), (1, 0)))),
    (((0, 0), (5, 0), (6, 4), (1, 4)), (((3, 2), (0, 1)),)),
    (((0, 0), (4, 0), (6, 2), (4, 4), (0, 4), (2, 2)), (((0, 2), (1, 0)),)),
    (((0, 0), (4, 0), (0, 8)), (((0, 0), (1, 2)),)),
    (((0, 0), (5, 0), (5, 5), (1, 5), (0, 4)), (((5, 0), (-1, 1)),)),
    (((1, 0), (2, 0), (2, 1), (3, 1), (3, 2), (2, 2), (2, 3), (1, 3), (1, 2), (0, 2), (0, 1), (1, 1)),
     (((1.5, 1.5), (0, 1)), ((1.5, 1.5), (1, 0)), ((1.5, 1.5), (1, 1)), ((1.5, 1.5), (1, -1)))),
)


def solve(k=(0, 1, 2, 3, 4, 5)):
    def folds(corners, axis):
        (a, b), (u, v) = axis
        image = set()
        for x, y in corners:
            t = 2 * ((x - a) * u + (y - b) * v) / (u * u + v * v)
            image.add((2 * a + t * u - x, 2 * b + t * v - y))
        return image == set(corners)
    return sum(not all(folds(DRAWN[i][0], axis) for axis in DRAWN[i][1]) for i in k)


def check(k=(0, 1, 2, 3, 4, 5)):
    def folds(corners, axis):
        (a, b), (u, v) = axis
        place = [((x - a) * u + (y - b) * v, (x - a) * v - (y - b) * u) for x, y in corners]
        return sorted(place) == sorted((along, -off) for along, off in place)
    wrong = 0
    for i in k:
        corners, axes = DRAWN[i]
        wrong += any(not folds(corners, axis) for axis in axes)
    return wrong

