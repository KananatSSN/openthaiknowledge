"""ข้อ 16 — area 1 means |AB⃗ × AC⃗| = 2 (ข true); the cross product is perpendicular to both AB⃗ and AC⃗, so to
their sum (ก true); |AB⃗||AC⃗| ≥ |AB⃗ × AC⃗| = 2, so ค is false; ง is the triangle rule (true): 3.

The answer is how many of ก–ง hold, with ข reading |AB⃗ × AC⃗| = v and ค reading |AB⃗||AC⃗| < w. ``check``
samples triangles of the given area and tests each statement on all of them."""

import math
import random

PARAMS = {'area': 1, 'v': 2, 'w': 2}
ANSWER = 3
VARIANTS = [{'v': 1}, {'area': 3, 'v': 6, 'w': 10}, {'area': 2, 'v': 2, 'w': 1}]


def solve(area=1, v=2, w=2):
    # ค can never hold for every triangle: stretching AB and shrinking the height keeps the area.
    return 1 + (v == 2 * area) + 0 + 1


def _cross(u, v):
    return (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])


def check(area=1, v=2, w=2):
    rng = random.Random(7)
    holds = [True] * 4
    for _ in range(400):
        A = [rng.uniform(-5, 5) for _ in range(3)]
        ab = [rng.uniform(-5, 5) for _ in range(3)]
        ac = [rng.uniform(-5, 5) for _ in range(3)]
        n = _cross(ab, ac)
        scale = math.sqrt(2 * area / math.sqrt(sum(x * x for x in n)))
        ab, ac = [x * scale for x in ab], [x * scale for x in ac]
        B = [a + x for a, x in zip(A, ab)]
        C = [a + x for a, x in zip(A, ac)]
        n = _cross(ab, ac)
        s = [x + y for x, y in zip(ab, ac)]
        bc = [c - b for b, c in zip(B, C)]
        holds[0] &= abs(sum(x * y for x, y in zip(n, s))) < 1e-9
        holds[1] &= abs(math.sqrt(sum(x * x for x in n)) - v) < 1e-9
        holds[2] &= math.dist(A, B) * math.dist(A, C) < w
        holds[3] &= all(abs(x + y - z) < 1e-9 for x, y, z in zip(ab, bc, ac))
    return sum(holds)
