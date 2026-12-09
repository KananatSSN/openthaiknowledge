"""ข้อ 34 — x² + y² ≤ 16 has domain and range [−4, 4]; 16x² + 25y² ≤ 400 has domain [−5, 5] and range [−4, 4]. D_r1 ∪ D_r2 = [−5, 5] and
R_r1 ∩ R_r2 = [−4, 4] (option 4).

The answer is (the union's ends, the intersection's ends). ``solve`` reads the radii and semi-axes; ``check`` scans a grid."""

PARAMS = {'r2': 16, 'ell': (16, 25, 400)}
ANSWER = ((-5.0, 5.0), (-4.0, 4.0))
VARIANTS = [{'r2': 36}, {'ell': (25, 16, 400)}, {'r2': 9, 'ell': (4, 9, 36)}]


def solve(r2=16, ell=(16, 25, 400)):
    import math
    r = math.sqrt(r2)
    a, b = math.sqrt(ell[2] / ell[0]), math.sqrt(ell[2] / ell[1])
    return (-max(r, a), max(r, a)), (-min(r, b), min(r, b))


def check(r2=16, ell=(16, 25, 400)):
    pts = [i / 4 for i in range(-40, 41)]
    d1 = [x for x in pts if any(x * x + y * y <= r2 for y in pts)]
    d2 = [x for x in pts if any(ell[0] * x * x + ell[1] * y * y <= ell[2] for y in pts)]
    rr1 = [y for y in pts if any(x * x + y * y <= r2 for x in pts)]
    rr2 = [y for y in pts if any(ell[0] * x * x + ell[1] * y * y <= ell[2] for x in pts)]
    u = d1 + d2
    i = [y for y in rr1 if y in rr2]
    return (min(u), max(u)), (min(i), max(i))
