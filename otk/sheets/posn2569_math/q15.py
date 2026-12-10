"""ข้อ 15 — the face areas are 240/2.5 = 96, 240/4 = 60 and 240/6 = 40, whose product is (xyz)², so the capacity is √(96·60·40) = 480.

The answer is the capacity for water V and depths h. ``check`` rebuilds the edges and the three depths."""

PARAMS = {'V': 240, 'h': (2.5, 4, 6)}
ANSWER = 480
VARIANTS = [{'V': 120, 'h': (1.25, 2, 3)}, {'V': 60, 'h': (1, 2, 3)}, {'V': 480, 'h': (4, 6, 8)}]
TOL = 1e-9


def solve(V=240, h=(2.5, 4, 6)):
    import math
    v = math.sqrt(V ** 3 / (h[0] * h[1] * h[2]))
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v


def check(V=240, h=(2.5, 4, 6)):
    import math
    A = [V / x for x in h]           # face areas xy, xz, yz
    x = math.sqrt(A[0] * A[1] / A[2])
    y, z = A[0] / x, A[1] / x
    for area, depth in ((x * y, h[0]), (x * z, h[1]), (y * z, h[2])):
        assert abs(V / area - depth) < 1e-9
    v = x * y * z
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
