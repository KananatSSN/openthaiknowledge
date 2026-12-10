"""ข้อ 4.2 — tiling a 10 × 25 m pool, 1.2 m deep at one end and 2 m at the other with a straight slope: floor 10·√(25² + 0.8²), the long
walls trapezia of 40 m² each and the end walls 12 m² and 20 m², about 362.13 m²; with 15% spare, 416.45 m². Shop B's box covers
25·0.2² = 1 m², so 417 boxes at 250 baht less 15% cost 88,612.50 baht: the 30,000-baht budget is not enough.

The answer is (boxes, cost, enough?). ``solve`` adds the face areas by formula; ``check`` builds the pool's corners and adds the faces'
areas from cross products.
"""

import math

PARAMS = {"L": 25.0, "W": 10.0, "shallow": 1.2, "deep": 2.0, "budget": 30000}
ANSWER = (417, 88612.5, False)
VARIANTS = [{"budget": 100000}, {"L": 12.0, "W": 6.0}, {"deep": 1.2}]
TOL = 1e-6
NOTE = ("The tiled surface (floor and all four walls) and the 15% spare on the area are the transcriber's assumptions; the item's "
        "comparison with shop A is a judgement and is not recorded.")


def _order(area):
    boxes = math.ceil(area * 1.15 / (25 * 0.2 * 0.2) - 1e-9)
    return boxes, round(boxes * 250 * 0.85, 2)


def solve(L=25.0, W=10.0, shallow=1.2, deep=2.0, budget=30000):
    area = W * math.hypot(L, deep - shallow) + 2 * (shallow + deep) / 2 * L + W * shallow + W * deep
    boxes, cost = _order(area)
    return (boxes, cost, cost <= budget)


def check(L=25.0, W=10.0, shallow=1.2, deep=2.0, budget=30000):
    def area(poly):
        sx = sy = sz = 0.0
        for i in range(len(poly)):
            (x1, y1, z1), (x2, y2, z2) = poly[i], poly[(i + 1) % len(poly)]
            sx += y1 * z2 - z1 * y2
            sy += z1 * x2 - x1 * z2
            sz += x1 * y2 - y1 * x2
        return math.sqrt(sx * sx + sy * sy + sz * sz) / 2

    faces = [
        [(0, 0, -shallow), (L, 0, -deep), (L, W, -deep), (0, W, -shallow)],
        [(0, 0, 0), (L, 0, 0), (L, 0, -deep), (0, 0, -shallow)],
        [(0, W, 0), (L, W, 0), (L, W, -deep), (0, W, -shallow)],
        [(0, 0, 0), (0, W, 0), (0, W, -shallow), (0, 0, -shallow)],
        [(L, 0, 0), (L, W, 0), (L, W, -deep), (L, 0, -deep)],
    ]
    boxes, cost = _order(sum(area(f) for f in faces))
    return (boxes, cost, cost <= budget)
