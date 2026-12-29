"""ข้อ 21 — 3d = 4a₁, so a₁₀ = a₁ + 9d = 13a₁ = 39.

``check`` tries first terms and tests a₄."""
PARAMS = {'a10': 39}
ANSWER = 3
VARIANTS = [{'a10': 65}]


def solve(a10=39):
    return a10 / 13


def check(a10=39):
    for a in range(1, 100):
        d = (a10 - a) / 9
        if abs(a + 3 * d - 5 * a) < 1e-9:
            return a
