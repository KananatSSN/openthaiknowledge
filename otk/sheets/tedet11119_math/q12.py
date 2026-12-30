"""ข้อ 12 — Two flips to the right undo each other, one flip down stays. The answer is the option number.

``check`` rolls the card over its edges on the plane; o lists the corners."""
PARAMS = {'o': [[[1, 1], [3, 1], [3, 3], [1, 2]], [[1, 1], [3, 1], [3, 2], [1, 3]], [[1, 3], [3, 3], [3, 2], [1, 1]], [[1, 3], [3, 3], [3, 1], [1, 2]], [[1, 3], [3, 3], [3, 1], [2, 1]]]}
ANSWER = 3
VARIANTS = [{'o': [[[1, 1], [3, 1], [3, 2], [1, 3]], [[1, 3], [3, 3], [3, 2], [1, 1]], [[1, 3], [3, 3], [3, 1], [1, 2]], [[1, 3], [3, 3], [3, 1], [2, 1]], [[1, 1], [3, 1], [3, 3], [1, 2]]]}]


def solve(o=[[[1, 1], [3, 1], [3, 3], [1, 2]], [[1, 1], [3, 1], [3, 2], [1, 3]], [[1, 3], [3, 3], [3, 2], [1, 1]], [[1, 3], [3, 3], [3, 1], [1, 2]], [[1, 3], [3, 3], [3, 1], [2, 1]]]):
    start = {(1, 1), (3, 1), (3, 2), (1, 3)}
    end = {(x, 4 - y) for x, y in start}
    return next(k for k, p in enumerate(o, 1) if {tuple(c) for c in p} == end)


def check(o=[[[1, 1], [3, 1], [3, 3], [1, 2]], [[1, 1], [3, 1], [3, 2], [1, 3]], [[1, 3], [3, 3], [3, 2], [1, 1]], [[1, 3], [3, 3], [3, 1], [1, 2]], [[1, 3], [3, 3], [3, 1], [2, 1]]]):
    p, x0, y0 = [(1, 1), (3, 1), (3, 2), (1, 3)], 0, 0
    for way in 'RDR':
        if way == 'R':
            x0 += 4
            p = [(2 * x0 - x, y) for x, y in p]
        else:
            p = [(x, 2 * y0 - y) for x, y in p]
            y0 -= 4
    seen = sorted([x - x0, y - y0] for x, y in p)
    return next(k for k, q in enumerate(o, 1) if sorted(q) == seen)

