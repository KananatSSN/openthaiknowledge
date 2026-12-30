"""ข้อ 3 — 24 m² of grass leave 16 m² of gravel: 32 bags for 1920 baht, together 2928.

``check`` finds x first; g is the 1008."""
PARAMS = {'g': 1008}
ANSWER = 2928
VARIANTS = [{'g': 1428}]


def solve(g=1008):
    return g + (40 - g // 42) * 120


def check(g=1008):
    x = next(k for k in range(1, 5) if 42 * (40 - k * (k + 1) - k * (k + 3)) == g)
    bags = 0
    while bags * 0.5 < x * (x + 1) + x * (x + 3):
        bags += 1
    return g + 60 * bags

