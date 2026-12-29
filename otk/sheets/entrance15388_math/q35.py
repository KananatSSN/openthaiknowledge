"""ข้อ 35 — r₁⁻¹ is x ≤ √(y − 3) with y ≥ 3, and in r₂ x ≤ 0.

``check`` tests the points of a grid."""
PARAMS = {'sign': 1}                            # x + sign · √(y² − 9) ≤ 0
ANSWER = '4'
VARIANTS = [{'sign': -1}]


def solve(sign=1):
    # with the minus sign √(y − 3) ≤ √(y² − 9), so r₁⁻¹ is inside r₂
    return '4' if sign > 0 else '3'


def check(sign=1):
    v = [k / 2 for k in range(-20, 21)]
    r1 = {(x, y) for x in v for y in v if x >= 3 and y <= (x - 3) ** 0.5}
    r2 = {(x, y) for x in v for y in v if y >= 3 and x + sign * (y * y - 9) ** 0.5 <= 0}
    b1, b2 = {(y, x) for x, y in r1}, {(y, x) for x, y in r2}
    return ', '.join(str(i) for i, t in enumerate((r1 < r2, r2 < r1, r1 < b2, r2 < b1), 1) if t)
