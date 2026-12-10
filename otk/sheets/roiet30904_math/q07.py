"""ข้อ 7 — a net of a prism on an equilateral-triangle base has 3 rectangles (printed as right triangles, a typo) and 2 equilateral triangles: option
2.

The answer is the option whose counts are (3 lateral faces, 2 bases). ``check`` counts the faces of the prism from its vertices."""

PARAMS = {'sides': 3, 'options': ((1, 4, 0), (2, 3, 2), (3, 2, 3), (4, 3, 3))}
ANSWER = 2
VARIANTS = [{'sides': 4, 'options': ((1, 4, 2), (2, 3, 2), (3, 2, 3), (4, 3, 3))}, {'options': ((1, 3, 2), (2, 2, 2), (3, 2, 3), (4, 3, 3))}, {'sides': 5, 'options': ((1, 4, 2), (2, 5, 2), (3, 2, 3), (4, 3, 3))}]
NOTE = 'The paper prints รูปสามเหลี่ยมมุมฉาก for the rectangular faces; read as rectangles.'


def solve(sides=3, options=((1, 4, 0), (2, 3, 2), (3, 2, 3), (4, 3, 3))):
    hits = [o for o, lat, base in options if (lat, base) == (sides, 2)]
    return hits[0] if len(hits) == 1 else None


def check(sides=3, options=((1, 4, 0), (2, 3, 2), (3, 2, 3), (4, 3, 3))):
    V = 2 * sides
    E = 3 * sides
    faces = 2 - V + E                              # Euler
    hits = [o for o, lat, base in options if lat + base == faces and base == 2]
    return hits[0] if len(hits) == 1 else None
