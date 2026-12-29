"""ข้อ 13 — focus (3, −1) and directrix y = 5: (x − 3)² = −12(y − 2).

``check`` tests points as far from the focus as from the line."""
PARAMS = {'d': 5}
ANSWER = '1'
VARIANTS = [{'d': -7}]
_O = ((12, -15), (-12, 33), (12, 21), (-12, -3))        # x² − 6x + ey + f = 0


def solve(d=5):
    v, p = (d - 1) / 2, (-1 - d) / 2
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if o == (-4 * p, 9 + 4 * p * v)) or 'ไม่มี'


def check(d=5):
    pts = []
    for x in (3, 6, 9, -3):                     # (x − 3)² + (y + 1)² = (y − d)²
        y = (d * d - 1 - (x - 3) ** 2) / (2 + 2 * d)
        assert abs(((x - 3) ** 2 + (y + 1) ** 2) ** 0.5 - abs(y - d)) < 1e-9
        pts.append((x, y))
    return ', '.join(str(i) for i, (e, f) in enumerate(_O, 1) if all(abs(x * x - 6 * x + e * y + f) < 1e-9 for x, y in pts)) or 'ไม่มี'
