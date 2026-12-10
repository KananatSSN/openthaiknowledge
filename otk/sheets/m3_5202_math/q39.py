"""ข้อ 39 — slant 5 over half-side 3 gives height 4, so (1/3)(36)(4) = 48 (option 3).

The answer is the volume for side s and slant sl. ``check`` builds the apex and sums slices."""

PARAMS = {'s': 6, 'sl': 5}
ANSWER = 48
VARIANTS = [{'s': 10, 'sl': 13}, {'s': 16, 'sl': 17}, {'s': 8, 'sl': 5}]
TOL = 1e-6


def solve(s=6, sl=5):
    import math
    h = math.sqrt(sl * sl - (s / 2) ** 2)
    v = s * s * h / 3
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v


def check(s=6, sl=5):
    import math
    h = math.sqrt(sl * sl - (s / 2) ** 2)
    N = 100000
    v = sum(s * s * (1 - (i + 0.5) / N) ** 2 * (h / N) for i in range(N))
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
