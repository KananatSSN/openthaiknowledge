"""ข้อ 5 — BC = 61, and cutting off a corner does not change the perimeter: 2(42 + 61) = 206.

``check`` adds the six sides for several points F; area is the 2562."""
PARAMS = {'area': 2562}
ANSWER = 206
VARIANTS = [{'area': 2100}]


def solve(area=2562):
    return 2 * (42 + area // 42)


def check(area=2562):
    bc = area / 42
    values = set()
    for x, y in ((20, 13), (10, 40), (35, 7)):
        # A = (0, 0), B, G, F, E, D
        pts = [(0, 0), (42, 0), (42, y), (x, y), (x, bc), (0, bc)]
        values.add(sum(abs(a - c) + abs(b - d) for (a, b), (c, d) in zip(pts, pts[1:] + pts[:1])))
    assert len(values) == 1
    return values.pop()
