"""ข้อ 8 — x² + 5x − 14 = (x − 2)(x + 7) and for x < 2, |x − 2| = −(x − 2), so the limit is −1/(2 + 7) = −1/9.

The answer is lim_{x→r⁻} |x − r|/((x − r)(x − s)). ``check`` evaluates just left of r."""

PARAMS = {'r': 2, 's': -7}
ANSWER = -1 / 9
TOL = 1e-6
VARIANTS = [{'s': 3}, {'r': -1, 's': 4}, {'r': 5, 's': 0}]


def solve(r=2, s=-7):
    return -1 / (r - s)


def check(r=2, s=-7):
    x = r - 1e-8
    return abs(x - r) / (x * x - (r + s) * x + r * s)
