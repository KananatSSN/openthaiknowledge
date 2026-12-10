"""ข้อ 1.18 — the rectangle is 7 × 24 (diagonal 25); the similar one with long side 12 has width 12·7/24 = 7/2, so 2A = 7.

The answer is 2A for diagonal d, side s and small long side L. ``check`` scales by a different route (areas)."""

PARAMS = {'d': 25, 's': 7, 'L': 12}
ANSWER = 7
VARIANTS = [{'L': 8}, {'d': 13, 's': 5}, {'d': 10, 's': 6, 'L': 4}]
TOL = 1e-9


def solve(d=25, s=7, L=12):
    import math
    other = math.sqrt(d * d - s * s)
    lng, sht = max(other, s), min(other, s)
    v = 2 * L * sht / lng
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v


def check(d=25, s=7, L=12):
    import math
    other = math.sqrt(d * d - s * s)
    area_ratio = (L / max(other, s)) ** 2
    small_area = other * s * area_ratio
    v = 2 * small_area / L
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
