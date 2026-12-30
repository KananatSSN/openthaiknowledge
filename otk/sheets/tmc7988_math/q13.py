"""ข้อ 13 — (x + 1)⁵ = −243/32 = (−3/2)⁵, so x = −2.5 (option C).

``check`` finds the zero by halving; c is the 243."""
PARAMS = {'c': 243}
ANSWER = -2.5
TOL = 1e-9
VARIANTS = [{'c': 1}]


def solve(c=243):
    r = next(k for k in range(1, 50) if k ** 5 == c)
    return -r / 2 - 1


def check(c=243):
    lo, hi = -50.0, 50.0
    for _ in range(200):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if 32 * (x + 1) ** 5 + c < 0 else (lo, x)
    return x

