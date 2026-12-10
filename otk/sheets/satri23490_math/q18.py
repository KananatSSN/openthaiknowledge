"""ข้อ 18 — a prism on a triangle has 2 triangular bases and 3 rectangular sides (option 4).

The answer is the option. ``sides`` is the base's number of sides. ``opts`` list (equilateral triangles, right triangles, rectangles).
``check`` counts faces from Euler's formula."""

PARAMS = {'sides': 3, 'opts': ((4, 0, 0), (2, 3, 0), (3, 0, 2), (2, 0, 3))}
ANSWER = 4
VARIANTS = [{'opts': ((2, 0, 3), (2, 3, 0))}, {'opts': ((3, 0, 2), (4, 0, 0), (2, 0, 3))}, {'opts': ((2, 0, 3),)}]


def solve(sides=3, opts=((4, 0, 0), (2, 3, 0), (3, 0, 2), (2, 0, 3))):
    want = (2, 0, sides)
    return opts.index(want) + 1 if want in opts else None


def check(sides=3, opts=((4, 0, 0), (2, 3, 0), (3, 0, 2), (2, 0, 3))):
    V, E = 2 * sides, 3 * sides
    faces = E - V + 2
    want = (2, 0, faces - 2)
    return opts.index(want) + 1 if want in opts else None
