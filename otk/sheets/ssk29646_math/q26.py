"""ข้อ 1.26 — with base perimeter p the cone's base is p²/(4π) and the square's p²/16: the ratio is 4/π (option 2).

The answer is the ratio. ``check`` uses p = 10 and h = 3."""

PARAMS = {'p': 10.0, 'h': 3.0}
ANSWER = 4 / 3.141592653589793
VARIANTS = [{'p': 4.0}, {'h': 9.0}, {'p': 7.0, 'h': 2.0}]
TOL = 1e-12


def solve(p=10.0, h=3.0):
    import math
    return (p * p / (4 * math.pi)) / (p * p / 16)


def check(p=10.0, h=3.0):
    import math
    r = p / (2 * math.pi)
    cone = math.pi * r * r * h / 3
    pyr = (p / 4) ** 2 * h / 3
    return cone / pyr
