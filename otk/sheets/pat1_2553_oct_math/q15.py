"""ข้อ 15 — |u⃗ + v⃗|² = |w⃗|²: 9 + 16 + 2u⃗·v⃗ = 49 gives 12: choice 3. In 1 the sign is turned round, 2 describes parallel vectors, 4 forgets the
product.

``w`` and ``dot`` are the 7 and 12. The answer lists the right choices. ``check`` tries small vectors and turns v⃗."""
import math
from itertools import product

PARAMS = {'w': 7, 'dot': 12}
ANSWER = (3,)
VARIANTS = [{'w': 5}, {'w': 5, 'dot': 0}, {'w': 1, 'dot': -12}]


def solve(w, dot):
    return (3,) if w * w == 9 + 16 + 2 * dot else ()


def check(w, dot):
    good = [True] * 4
    for a, b, c, d in product(range(-2, 3), repeat=4):
        uv, uu, vv = a * c + b * d, a * a + b * b, c * c + d * d
        good[0] &= uv * uv >= uu * vv
        good[1] &= uv * uv != uu * vv or uv == 0
        good[3] &= (a - c) ** 2 + (b - d) ** 2 == uu - vv
    lo, hi = 0.0, math.pi
    for _ in range(200):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if math.hypot(3 + 4 * math.cos(t), 4 * math.sin(t)) > w else (lo, t)
    good[2] = abs(12 * math.cos(lo) - dot) < 1e-6
    return tuple(i for i, g in enumerate(good, 1) if g)
