"""ข้อ 1.20 — a parallelogram's area is base × height = 7 × 3 = 21, not 35 (statement 3 is false); the square, door and rhombus
(side 30, height 20) are right.

The answer is the false statement. ``check`` uses the shoelace formula on each shape."""

from fractions import Fraction

PARAMS = {'s': 5, 'door': (2, 7, 2), 'par': (5, 7, 3), 'rh': (120, 20)}
ANSWER = 3
VARIANTS = [{'s': 6}, {'par': (5, 7, 5)}, {'rh': (100, 20)}]


def solve(s=5, door=(2, 7, 2), par=(5, 7, 3), rh=(120, 20)):
    sts = [s * s == 25, Fraction(door[0] * door[1], door[2]) == 7, par[1] * par[2] == 35, rh[0] // 4 * rh[1] == 600]
    bad = [i + 1 for i, s in enumerate(sts) if not s]
    return bad[0] if len(bad) == 1 else (tuple(bad) if bad else 0)


def check(s=5, door=(2, 7, 2), par=(5, 7, 3), rh=(120, 20)):
    import math
    shoe = lambda P: abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:] + P[:1]))) / 2
    side = rh[0] / 4
    off = math.sqrt(side * side - rh[1] * rh[1])
    off2 = math.sqrt(par[0] ** 2 - par[2] ** 2)
    sts = [shoe([(0, 0), (s, 0), (s, s), (0, s)]) == 25, shoe([(0, 0), (door[0], 0), (door[0], door[1] / door[2]), (0, door[1] / door[2])]) == 7,
           abs(shoe([(0, 0), (par[1], 0), (par[1] + off2, par[2]), (off2, par[2])]) - 35) < 1e-9,
           abs(shoe([(0, 0), (side, 0), (side + off, rh[1]), (off, rh[1])]) - 600) < 1e-9]
    bad = [i + 1 for i, s in enumerate(sts) if not s]
    return bad[0] if len(bad) == 1 else (tuple(bad) if bad else 0)
