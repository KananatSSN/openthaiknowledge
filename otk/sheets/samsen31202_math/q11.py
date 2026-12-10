"""ข้อ 11 — 58° + 32° = 90°, so A is a right angle: xy = 2·area = AD·BC = 48.

The answer is xy. ``check`` places A above BC at height AD with a right angle at A and multiplies the measured sides."""

PARAMS = {'ad': 4, 'bc': 12, 'b': 58.0, 'c': 32.0}
ANSWER = 48
VARIANTS = [{'bc': 10, 'ad': 5}, {'ad': 3}, {'b': 45.0, 'c': 45.0, 'ad': 6}]
NOTE = 'The printed AD and the angles only agree for some triangles; xy = AD·BC needs only the right angle.'


def solve(ad=4, bc=12, b=58.0, c=32.0):
    assert b + c == 90
    return ad * bc


def check(ad=4, bc=12, b=58.0, c=32.0):
    import math
    assert abs(180 - b - c - 90) < 1e-9
    p = (bc - math.sqrt(bc * bc - 4 * ad * ad)) / 2          # foot D at (p, 0) with ∠A = 90°: p(bc − p) = ad²
    A = (p, float(ad))
    x, y = math.dist(A, (0.0, 0.0)), math.dist(A, (float(bc), 0.0))
    assert abs(x * x + y * y - bc * bc) < 1e-9
    return int(round(x * y)) if abs(x * y - round(x * y)) < 1e-9 else x * y
