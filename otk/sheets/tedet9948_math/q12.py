"""ข้อ 12 — 3 · 150 less twice the contact area 3 · 5.

``check`` builds the figure from small cubes of 1 cm; g is the gap 2 cm."""
PARAMS = {'g': 2}
ANSWER = 420
VARIANTS = [{'g': 3}]


def solve(g=2):
    return 3 * 150 - 2 * (5 - g) * 5


def check(g=2):
    box = lambda x0, z0: {(x, y, z) for x in range(x0, x0 + 5) for y in range(5) for z in range(z0, z0 + 5)}
    solid = box(0, 0) | box(5 + g, 0) | box(4, 5)   # the top cube bridges the gap
    assert 4 < 5 and 4 + 5 > 5 + g
    return sum((x + a, y + b, z + c) not in solid for x, y, z in solid for a, b, c in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)))

