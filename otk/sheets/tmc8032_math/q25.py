"""ข้อ 25 — The squares of the medians add up to 3/4 of those of the sides: 2025 · 4/3 = 2700.

``check`` scales triangles given by coordinates; m is the sum for the medians."""
PARAMS = {'m': 2025}
ANSWER = 2700
VARIANTS = [{'m': 300}]


def solve(m=2025):
    return 4 * m / 3


def check(m=2025):
    values = set()
    for t in (((0, 0), (4, 1), (2, 7)), ((1, -3), (9, 2), (-2, 5))):
        def far(p, q):
            return (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2
        sides = medians = 0
        for k in range(3):
            a, b, c = t[k], t[k - 1], t[k - 2]
            sides += far(a, b)
            medians += far(a, ((b[0] + c[0]) / 2, (b[1] + c[1]) / 2))
        values.add(round(sides * m / medians, 6))
    assert len(values) == 1
    return values.pop()
