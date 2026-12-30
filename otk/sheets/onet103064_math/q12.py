"""ข้อ 12 — Four triangles around a square make a pyramid with the base perimeter 16. The answer is the option number.

``check`` counts faces and corners; a is the side."""
PARAMS = {'a': 4}
ANSWER = 2
VARIANTS = [{'a': 3}]


def solve(a=4):
    return 2 if a == 4 else 1


def check(a=4):
    faces, edges = 5, (4 * 3 + 4) // 2
    corners = 2 + edges - faces
    # a pyramid has as many corners as faces, a prism with 5 faces has 6 corners
    kind = 'pyramid' if corners == faces else 'prism'
    options = (('pyramid', 12), ('pyramid', 16), ('prism', 12), ('prism', 16))
    return options.index((kind, 4 * a)) + 1

