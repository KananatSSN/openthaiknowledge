"""ข้อ 35 — กวี has 38 + 2 · 12 = 62, and 62 − 1.5 · 14 = 41.

``check`` tries halves for the class mean."""
PARAMS = {'m': 38, 's': 12, 'z': 2, 'S': 14, 'Z': 1.5}
ANSWER = 41
VARIANTS = [{'Z': 2}, {'s': 10}]


def solve(m=38, s=12, z=2, S=14, Z=1.5):
    return m + z * s - Z * S


def check(m=38, s=12, z=2, S=14, Z=1.5):
    x = next(k / 2 for k in range(0, 400) if (k / 2 - m) / s == z)
    return next(k / 2 for k in range(0, 400) if (x - k / 2) / S == Z)
