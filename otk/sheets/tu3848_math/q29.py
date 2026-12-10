"""ข้อ 29 — differences give (a − c)(b − 1) = −8, (a − c)(d − 1) = −7, (b − d)(a − 1) = −53, (b − d)(c − 1) = −52; with b − 1 = 8t,
d − 1 = 7t, a − 1 = 53s, c − 1 = 52s and st = −1, the first equation becomes 105s − 15/s = 440, so a + b + c + d = 4 + 105s − 15/s =
444 (both real solutions).

The answer is a + b + c + d. ``solve`` runs Newton's method from many starts; ``check`` uses the substitution above."""

PARAMS = {'r': (19, 27, 79, 72)}
ANSWER = 444
VARIANTS = [{'r': (19, 27, 79, 70)}, {'r': (19, 25, 79, 72)}, {'r': (10, 27, 79, 72)}]
TOL = 1e-6


def solve(r=(19, 27, 79, 72)):
    import numpy as np
    r1, r2, r3, r4 = r
    def F(v):
        a, b, c, d = v
        return np.array([a * b + c + d - r1, b * c + d + a - r2, c * d + a + b - r3, d * a + b + c - r4])
    sums = set()
    for i in range(400):
        v = np.array([((i * 7919) % 97) - 48.0, ((i * 104729) % 89) - 44.0, ((i * 1299709) % 83) - 41.0, ((i * 15485863) % 79) - 39.0]) * 3
        for _ in range(60):
            a, b, c, d = v
            J = np.array([[b, a, 1, 1], [1, c, b, 1], [1, 1, d, c], [d, 1, 1, a]])
            if abs(np.linalg.det(J)) < 1e-9:
                break
            v = v - np.linalg.solve(J, F(v))
            if not np.all(np.isfinite(v)) or np.max(np.abs(v)) > 1e8:
                break
        if np.linalg.norm(F(v)) < 1e-9:
            sums.add(round(float(sum(v)), 6))
    assert len(sums) == 1, sums
    v = sums.pop()
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v


def check(r=(19, 27, 79, 72)):
    import math
    r1, r2, r3, r4 = r
    be, de = r1 - r2, r4 - r3      # (a - c)(b - 1), (a - c)(d - 1)
    al, ga = r1 - r4, r2 - r3      # (b - d)(a - 1), (b - d)(c - 1)
    # a - 1 = al*s, c - 1 = ga*s, b - 1 = be*t, d - 1 = de*t, and (al - ga) s * be t = be  =>  t = 1 / ((al - ga) s)
    k = 1 / (al - ga)
    # first equation times s: (1 + al s)(s + be k) + (1 + ga s) s + (s + de k) = r1 s
    A2 = al + ga
    B2 = 1 + al * be * k + 1 + 1 - r1
    C2 = be * k + de * k
    out = set()
    disc = B2 * B2 - 4 * A2 * C2
    for sg in (1, -1):
        s = (-B2 + sg * math.sqrt(disc)) / (2 * A2)
        t = k / s
        out.add(round(4 + A2 * s + (be + de) * t, 6))
    assert len(out) == 1
    v = out.pop()
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
