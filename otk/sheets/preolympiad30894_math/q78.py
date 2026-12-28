"""ข้อ 78 — D is the centre of the circle through A, B, C: DB = DC = DA, so ข, ค and ง hold; ก needs A = C.

Legs ab and bc; the answer lists the wrong statements. ``check`` measures from coordinates."""
import math

PARAMS = {'ab': 4, 'bc': 3}
ANSWER = 'ก'
VARIANTS = [{'ab': 5}, {'bc': 9}, {'ab': 2, 'bc': 7}]


def solve(ab=4, bc=3):
    a = math.atan2(bc, ab)
    bdc = math.pi - 2 * (math.pi / 2 - a)        # base angles of △BDC equal ∠C
    truth = {'ก': ab == bc, 'ข': True, 'ค': True, 'ง': math.isclose(bdc, 2 * a)}
    return ', '.join(k for k, t in truth.items() if not t)


def check(ab=4, bc=3):
    A, B, C = (0.0, float(ab)), (0.0, 0.0), (float(bc), 0.0)
    D = (bc / 2, ab / 2)

    def angle(p, q, r):
        m, n = (p[0] - q[0], p[1] - q[1]), (r[0] - q[0], r[1] - q[1])
        return math.acos((m[0] * n[0] + m[1] * n[1]) / math.hypot(*m) / math.hypot(*n))

    truth = {'ก': math.isclose(angle(B, A, D), angle(B, C, D)), 'ข': math.isclose(math.dist(B, D), math.dist(D, C)),
             'ค': math.isclose(bc * D[1] / 2, ab * D[0] / 2), 'ง': math.isclose(angle(B, D, C), 2 * angle(B, A, D))}
    return ', '.join(k for k, t in truth.items() if not t)
