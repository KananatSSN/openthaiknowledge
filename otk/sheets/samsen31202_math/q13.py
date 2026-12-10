"""ข้อ 13 — the C shape is 6.5 wide and 6 tall, 3 deep, with 0.5-thick plates and a 2.5-thick wall. Seen from the front, top and right,
the hidden faces are the back (19), the left side (18), the bottom (19.5) and the underside of the top plate (4 × 3 = 12): 68.5.

The answer is the hidden area. Lengths are in half units. ``check`` builds the solid from half-unit cubes and adds the faces whose
outward normals point back, left or down."""

PARAMS = {'w': 13, 'h': 12, 't': 1, 'wall': 5, 'd': 6}
ANSWER = 68.5
VARIANTS = [{'d': 8}, {'wall': 7}, {'h': 14, 't': 2}]
NOTE = "Which faces are hidden is read from the figure's viewpoint (front, top and right visible)."


def solve(w=13, h=12, t=1, wall=5, d=6):
    area_cs = 2 * w * t + wall * (h - 2 * t)
    back = area_cs
    left = h * d
    bottom = w * d
    under_top = (w - wall) * d
    return (back + left + bottom + under_top) / 4


def check(w=13, h=12, t=1, wall=5, d=6):
    cells = {(x, y) for x in range(w) for y in range(h) if y < t or y >= h - t or x < wall}
    hidden = len(cells)                               # back faces: one per cell of the cross-section
    for (x, y) in cells:
        if (x - 1, y) not in cells:
            hidden += d
        if (x, y - 1) not in cells:
            hidden += d
    return hidden / 4
