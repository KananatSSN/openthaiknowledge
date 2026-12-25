"""ข้อ 44 — |b⃗| = 3. Squaring, 12 + 2a⃗·b⃗ = 2t²; and a⃗·b⃗ + c⃗·(a⃗ + b⃗) = a⃗·b⃗ + 2t = 9. So t² + 2t − 15 = 0, t = 3.

a2 = |a⃗|², b2 = |b⃗|², c2 = |c⃗|² and ``total`` is the 9. ``check`` turns b⃗ in a plane and measures the sum."""
import math

PARAMS = {'a2': 3, 'b2': 9, 'c2': 2, 'total': 9}
ANSWER = 3
TOL = 1e-8
VARIANTS = [{'total': 6}, {'c2': 1}, {'a2': 4, 'b2': 16, 'c2': 3, 'total': 12}]


def solve(a2, b2, c2, total):
    k = 2 * total + a2 + b2                              # c2 t² + 2 c2 t − k = 0
    return -1 + math.sqrt(1 + k / c2)


def check(a2, b2, c2, total):
    a, b = (math.sqrt(a2), 0.0), math.sqrt(b2)

    def parts(angle):
        bv = (b * math.cos(angle), b * math.sin(angle))
        s = (a[0] + bv[0], bv[1])
        t = math.hypot(*s) / math.sqrt(c2)
        c = (s[0] / t, s[1] / t)
        dot = lambda u, v: u[0] * v[0] + u[1] * v[1]
        return t, dot(a, bv) + dot(bv, c) + dot(c, a)
    lo, hi = 0.0, math.pi - 1e-9                         # the sum falls as b⃗ turns away
    assert parts(lo)[1] > total > parts(hi)[1]
    for _ in range(100):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if parts(m)[1] > total else (lo, m)
    return parts(lo)[0]
