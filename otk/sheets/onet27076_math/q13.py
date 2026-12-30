"""ข้อ 13 — 4/3 · r³ = 252 − 500/3 = 256/3, so r = 4 and the surface is 64π. The answer is the factor of π.

``check`` tries the radii; v is the 252."""
PARAMS = {'v': 252}
ANSWER = 64
VARIANTS = [{'v': 168}]


def solve(v=252):
    r = round(((v - 500 / 3) * 3 / 4) ** (1 / 3))
    return 4 * r * r


def check(v=252):
    r = next(k for k in range(1, 100) if 4 * k ** 3 + 4 * 5 ** 3 == 3 * v)
    return 4 * r * r

