"""ข้อ 10 — On [1.5, 4] the greatest |(x − 2)² − 1| is 3, at x = 4; 3 solves x² − 5x + 6 = 0.

``check`` takes the greatest value on a grid with both ends."""
PARAMS = {'r': 5}                               # |4x − 11| ≤ r
ANSWER = '1'
VARIANTS = [{'r': 9}]


def _pick(a):
    q = ((-5, 6), (2, -3), (-3, 2), (5, 4))
    return ', '.join(str(i) for i, (b, c) in enumerate(q, 1) if abs(a * a + b * a + c) < 1e-9) or 'ไม่มี'


def solve(r=5):
    lo, hi = (11 - r) / 4, (11 + r) / 4
    return _pick(max(abs((x - 2) ** 2 - 1) for x in (lo, hi, 2)))


def check(r=5):
    lo, hi = (11 - r) / 4, (11 + r) / 4
    return _pick(max(abs(x * x - 4 * x + 3) for x in (lo + (hi - lo) * k / 5000 for k in range(5001))))
