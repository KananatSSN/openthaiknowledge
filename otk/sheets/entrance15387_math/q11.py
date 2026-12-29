"""ข้อ 11 — the centre is (6, −4) and the line is 4x − 3y = 36.

``check`` finds the centre as the middle of the widest and highest points."""
PARAMS = {'d': -48}                             # 4x² + 9y² + dx + 72y + 144 = 0
ANSWER = '3'
VARIANTS = [{'d': 0}]
_O = (12, -12, -36, 36)                         # 4x − 3y + k = 0


def solve(d=-48):
    return ', '.join(str(i) for i, k in enumerate(_O, 1) if 4 * (-d / 8) - 3 * (-4) + k == 0) or 'ไม่มี'


def check(d=-48):
    pts = [(x / 4, y / 4) for x in range(-80, 81) for y in range(-80, 81)
           if 4 * (x / 4) ** 2 + 9 * (y / 4) ** 2 + d * x / 4 + 18 * y + 144 <= 0]
    cx, cy = sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)
    return ', '.join(str(i) for i, k in enumerate(_O, 1) if abs(4 * cx - 3 * cy + k) < 1e-9) or 'ไม่มี'
