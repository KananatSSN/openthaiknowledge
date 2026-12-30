"""ข้อ 24 — OA = 1, OB = k, OC = k², OD = k³, OE = k⁴: k⁴ − 1 = 1 + k² gives k² = 2.

``check`` finds k by bisection; r is EA : AC."""
PARAMS = {'r': 1}
ANSWER = 2
VARIANTS = [{'r': 3}]


def solve(r=1):
    return 1 + r


def check(r=1):
    lo, hi = 1.0, 9.0
    for _ in range(200):
        k = (lo + hi) / 2
        B, D = k, k * k * k
        C, E = B * B, D * D / (k * k)        # heights in the right triangles
        lo, hi = (k, hi) if E - 1 < r * (1 + C) else (lo, k)
    return round(k * k, 9)

