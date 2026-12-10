"""ข้อ 34 — x² + y² ≤ 4 has domain and range [−2, 2]; 9x² + 4y² ≤ 36 has domain [−2, 2] and range [−3, 3].

The answer is (D_f, R_f, D_g, R_g) as interval ends. ``solve`` reads the radius and semi-axes; ``check`` scans a grid."""

PARAMS = {'r2': 4, 'ell': (9, 4, 36)}
ANSWER = ((-2.0, 2.0), (-2.0, 2.0), (-2.0, 2.0), (-3.0, 3.0))
VARIANTS = [{'r2': 9}, {'ell': (4, 9, 36)}, {'r2': 1, 'ell': (1, 4, 16)}]


def solve(r2=4, ell=(9, 4, 36)):
    import math
    r = math.sqrt(r2)
    a, b = math.sqrt(ell[2] / ell[0]), math.sqrt(ell[2] / ell[1])
    return (-r, r), (-r, r), (-a, a), (-b, b)


def check(r2=4, ell=(9, 4, 36)):
    pts = [i / 4 for i in range(-40, 41)]
    inf = lambda x, y: x * x + y * y <= r2
    ing = lambda x, y: ell[0] * x * x + ell[1] * y * y <= ell[2]
    ext = lambda v: (min(v), max(v))
    return (ext([x for x in pts if any(inf(x, y) for y in pts)]), ext([y for y in pts if any(inf(x, y) for x in pts)]),
            ext([x for x in pts if any(ing(x, y) for y in pts)]), ext([y for y in pts if any(ing(x, y) for x in pts)]))
