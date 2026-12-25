"""ข้อ 10 — |z| = |w| = r and r⁴ + 1 = 4r², so |z| = (√3 ± 1)/√2. No printed choice is right, and the key prints "-".

``d`` is the 1 of |z − w|. The answer is both values. ``check`` finds the angle between z and w by bisection and builds the numbers."""
import cmath
import math

PARAMS = {'d': 1}
ANSWER = ((math.sqrt(3) - 1) / math.sqrt(2), (math.sqrt(3) + 1) / math.sqrt(2))
VARIANTS = [{'d': 0.5}, {'d': 1.5}, {'d': 1.9}]


def solve(d):
    return tuple(math.sqrt(2 + s * math.sqrt(4 - d * d)) for s in (-1, 1))


def check(d):
    out = []
    for lo, hi in ((math.pi / 4, math.pi / 2), (math.pi / 4, 0.0)):
        # half the angle between z and w is t, and r = 2 cos t; |z − w| falls from lo to hi
        for _ in range(200):
            t = (lo + hi) / 2
            lo, hi = (t, hi) if 2 * (2 * math.cos(t)) * math.sin(t) > d else (lo, t)
        r = 2 * math.cos(lo)
        z, w = cmath.rect(r, -math.pi / 2 + lo), cmath.rect(r, -math.pi / 2 - lo)
        assert abs(1 / z + 1 / w - 1j) < 1e-9 and abs(abs(w) ** 2 - abs(z + w)) < 1e-9 and abs(abs(z - w) - d) < 1e-9
        out.append(abs(z))
    return tuple(out)
