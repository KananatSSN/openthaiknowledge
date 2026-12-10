"""ข้อ 17 — the cuboctahedron with edge e comes from a cube of edge e√2 less eight corners of volume (1/6)(e√2/2)³ each: 5/6 of the cube,
(5/6)(e√2)³ = 5√2/3 for e = 1.

The answer is the volume for edge e. ``check`` adds up the corner tetrahedra from coordinates."""

PARAMS = {'e': 1.0}
ANSWER = 2.357022603955158
VARIANTS = [{'e': 2.0}, {'e': 0.5}, {'e': 3.0}]
TOL = 1e-9


def solve(e=1.0):
    import math
    return 5 * math.sqrt(2) / 3 * e ** 3


def check(e=1.0):
    import math
    a = e * math.sqrt(2)
    h = a / 2
    corner = abs(h * h * h) / 6             # tetrahedron with three perpendicular legs h
    # confirm the cut edges have length e: distance between (h, 0, 0) and (0, h, 0)
    assert abs(math.dist((h, 0, 0), (0, h, 0)) - e) < 1e-12
    return a ** 3 - 8 * corner
