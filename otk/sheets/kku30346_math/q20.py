"""ข้อ 20 — r is the disc x² + y² ≤ 2, s is |y| ≥ |x|. D_(r∩s) = [−1, 1]; D_r ∩ D_s = [−√2, √2] ∩ ℝ = [−√2, √2] (true);
R_(r∩s) = [−√2, √2], not [0, √2]; R_r ∩ R_s = [−√2, √2], not [0, 1]. Option 2.

The answer is the true option. ``R2`` is the disc's r². ``solve`` reads the extents; ``check`` scans a grid.
"""

import math

PARAMS = {"R2": 2}
ANSWER = 2
VARIANTS = [{"R2": 8}, {"R2": 18}, {"R2": 0.5}]


def _pick(c):
    hits = [k for k, v in c.items() if v]
    return hits[0] if len(hits) == 1 else (tuple(hits) if hits else None)


def solve(R2=2):
    R = math.sqrt(R2)
    d_rs, d_r, r_rs, r_r = (-R / math.sqrt(2), R / math.sqrt(2)), (-R, R), (-R, R), (-R, R)
    same = lambda u, v: all(math.isclose(a, b, abs_tol=1e-6) for a, b in zip(u, v))
    return _pick({1: same(d_rs, (-math.sqrt(2), math.sqrt(2))), 2: same(d_r, (-math.sqrt(2), math.sqrt(2))),
                  3: same(r_rs, (0, math.sqrt(2))), 4: same(r_r, (0, 1))})


def check(R2=2):
    n = 1200
    L = 2 * math.sqrt(R2) + 1
    g = [-L + 2 * L * i / n for i in range(n + 1)]
    in_r = lambda x, y: x * x + y * y <= R2
    in_s = lambda x, y: y * y >= x * x
    d_rs = [x for x in g if any(in_r(x, y) and in_s(x, y) for y in (0, x, -x, math.copysign(abs(x), 1)))]
    d_r = [x for x in g if in_r(x, 0)]
    r_rs = [y for y in g if in_r(0, y)]                # (0, y) lies in s for every y
    ext = lambda v: (min(v), max(v))
    close = lambda u, v: all(abs(a - b) < 3 * L / n for a, b in zip(u, v))
    return _pick({1: close(ext(d_rs), (-math.sqrt(2), math.sqrt(2))), 2: close(ext(d_r), (-math.sqrt(2), math.sqrt(2))),
                  3: close(ext(r_rs), (0, math.sqrt(2))), 4: close(ext(r_rs), (0, 1))})
