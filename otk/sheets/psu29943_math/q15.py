"""ข้อ 15 — the first equation is (1 − x)(1 + y)(1 − z) = 0, so x = 1, y = −1 or z = 1. With x + y + z = 10, x = 1 (or z = 1) leaves
the other two adding to 9, least 1 + 81/2 = 41.5; y = −1 gives 1 + 121/2 = 61.5. The least is 41.5.

The answer is the minimum. ``solve`` uses the factorisation; ``check`` scans the three planes on a fine grid."""

PARAMS = {'s': 10}
ANSWER = 41.5
VARIANTS = [{'s': 4}, {'s': 0}, {'s': 20}]
TOL = 1e-6


def solve(s=10):
    cands = [1 + (s - 1) ** 2 / 2, 1 + (s + 1) ** 2 / 2]
    return min(cands)


def check(s=10):
    best = None
    for fixed, val in ((0, 1), (1, -1), (2, 1)):
        for k in range(-4000, 4001):
            t = k / 100
            u = s - val - t
            v = val * val + t * t + u * u
            best = v if best is None or v < best else best
    return round(best, 6)
