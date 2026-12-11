"""ข้อ 15 — B = 90° − A and the left side is 2 + 2cos(2A − B) = 2 + 2cos(3A − 90°) = 3, so 3A − 90° = ±60°: A = 10° or
50°. A ≤ B keeps A = 10°, and tan 3A = tan 30° = 1/√3.

The right side is T. ``check`` scans A in (0°, 45°] for roots of the original expression and takes tan 3A."""
import math

PARAMS = {'T': 3}
ANSWER = 1 / math.sqrt(3)
TOL = 1e-7
VARIANTS = [{'T': 2.5}, {'T': 2.2}, {'T': 3.2}]


def solve(T=3):
    c = (T - 2) / 2
    sols = []
    if -1 <= c <= 1:
        for s in (1, -1):
            A = (90 + s * math.degrees(math.acos(c))) / 3
            if 0 < A <= 45 and abs(math.cos(math.radians(3 * A))) > 1e-12:
                sols.append(A)
    if len({round(a, 9) for a in sols}) != 1:
        return None
    return math.tan(math.radians(3 * sols[0]))


def check(T=3):
    def E(A):
        a, b = math.radians(A), math.radians(90 - A)
        return (math.cos(2 * a) + math.cos(b)) ** 2 + (math.sin(2 * a) + math.sin(b)) ** 2 - T
    grid = [k / 1000 for k in range(1, 45001)]
    roots = []
    for lo, hi in zip(grid, grid[1:]):
        if E(lo) == 0:
            roots.append(lo)
        elif E(lo) * E(hi) < 0:
            for _ in range(100):
                mid = (lo + hi) / 2
                lo, hi = (lo, mid) if E(lo) * E(mid) <= 0 else (mid, hi)
            roots.append((lo + hi) / 2)
    if abs(E(45)) < 1e-12:
        roots.append(45)
    return math.tan(math.radians(3 * roots[0])) if len(roots) == 1 else None
