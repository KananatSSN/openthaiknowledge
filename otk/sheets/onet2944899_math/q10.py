"""ข้อ 10 — ∠BAD = 70° and ∠BDA = 50°, so ∠ABD = 60° and AD ≠ BD. The figure is symmetric, so the others are right. The answer is the option number.

``check`` builds the figure with coordinates; out is the 110."""
from math import hypot, radians, tan

PARAMS = {'out': 110}
ANSWER = 3
VARIANTS = [{'out': 115}]


def solve(out=110):
    bad, bda = 180 - out, 50
    # AD lies opposite to angle ABD, BD opposite to angle BAD
    return 3 if 180 - bad - bda != bad else None


def check(out=110):
    u, v = tan(radians(180 - out)), tan(radians(50))
    x = v / (u + v)                                            # AD = 1; line AB meets line DB
    b, c = (x, u * x), (1 - x, u * x)
    a, d = (0, 0), (1, 0)

    def dist(p, r):
        return hypot(p[0] - r[0], p[1] - r[1])
    o = (0.5, v / 2)
    ok = (abs(dist(a, o) - dist(d, o)) < 1e-9 and abs(dist(o, b) - dist(o, c)) < 1e-9 and abs(dist(a, b) - dist(d, c)) < 1e-9,
          abs(dist(a, o) / dist(c, o) - dist(d, o) / dist(b, o)) < 1e-9, abs(dist(a, d) - dist(b, d)) < 1e-9, abs(b[1] - c[1]) < 1e-9)
    bad = [k for k, w in enumerate(ok, 1) if not w]
    return bad[0] if len(bad) == 1 else None

