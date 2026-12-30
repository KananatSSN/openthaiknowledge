"""ข้อ 20 — 96/v − 96/(v + 12) = 2/3 gives v = 36: the faster train runs at 48 km/h and the slower takes 2 h 40 min: only 1 holds.

``check`` bisects the speed; d is the 96."""
PARAMS = {'d': 96}
ANSWER = '1'
VARIANTS = [{'d': 16 * 7 * 1.5}]


def solve(d=96):
    # v(v + 12) = 18d
    v = -6 + (36 + 18 * d) ** 0.5
    return ', '.join(k for k, ok in (('1', abs(v + 12 - 48) < 1e-9), ('2', abs(d / v - 2) < 1e-9)) if ok) or 'ไม่มี'


def check(d=96):
    lo, hi = 0.001, 1000.0
    for _ in range(200):
        v = (lo + hi) / 2
        lo, hi = (v, hi) if d / v - d / (v + 12) > 2 / 3 else (lo, v)
    return ', '.join(k for k, ok in (('1', abs(lo - 36) < 1e-6), ('2', abs(d / lo - 2) < 1e-6)) if ok) or 'ไม่มี'
