"""ข้อ 11 — the false statement about lines is number 4: the parallel lines x − 2y ± 5 = 0 are 10/√5 = 2√5 apart, not 2.

``far`` is the constant of the last pair of lines. The answer lists the false statements. ``check`` measures the
distances as the least distance from sampled points."""
from math import hypot, sqrt

PARAMS = {'far': 5}
ANSWER = '4'
VARIANTS = [{'far': sqrt(5)}]


def solve(far=5):
    truth = [3 == 3 / 1, -5 * (1 / 5) == -1, abs(-10) / hypot(3, 4) == 2, abs(2 * far / hypot(1, 2) - 2) < 1e-9]
    return ', '.join(str(i) for i, t in enumerate(truth, 1) if not t) or 'ไม่มี'


def check(far=5):
    def nearest(x0, y0, dx, dy, px=0, py=0):        # shrink a step along the line towards the nearest point
        t, step = 0.0, 8.0
        while step > 1e-12:
            best = min((hypot(x0 + s * dx - px, y0 + s * dy - py), s) for s in (t - step, t, t + step))
            t, step = best[1], step if best[1] != t else step / 2
        return hypot(x0 + t * dx - px, y0 + t * dy - py)
    parallel = (3 * 1 + 2) - (3 * 0 + 2) == (3 * 1 - 4) - (3 * 0 - 4)
    right_angle = 1 * 5 + (-5) * 1 == 0
    truth = [parallel, right_angle, abs(nearest(0, 2.5, 4, -3) - 2) < 1e-6,
             abs(nearest(far, 0, 2, 1, -far, 0) - 2) < 1e-6]
    return ', '.join(str(i) for i, t in enumerate(truth, 1) if not t) or 'ไม่มี'
