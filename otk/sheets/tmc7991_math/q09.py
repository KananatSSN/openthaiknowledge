"""ข้อ 9 — (x − 6)² + y² = x² + (y − 8)² gives 3x − 4y = −7.

``check`` tests the options at many points; q is the 8 of the second point."""
PARAMS = {'q': 8}
ANSWER = 'จ'
VARIANTS = [{'q': 4}]


def solve(q=8):
    # 12x − 2qy = 36 − q²: proportional to 3x − 4y = −7 only for q = 8
    return 'จ' if q == 8 else 'ไม่มี'


def check(q=8):
    options = (lambda x, y: (x - 6) ** 2 + (y - 8) ** 2 == 100, lambda x, y: x * x + (y - 8) ** 2 == 100,
               lambda x, y: (x - 6) ** 2 + y * y == 100, lambda x, y: 4 * x + 3 * y == 24, lambda x, y: 3 * x - 4 * y == -7)
    pts = [(i / 4, j / 4) for i in range(-60, 61) for j in range(-60, 61)]
    same = [(x - 6) ** 2 + y * y == x * x + (y - q) ** 2 for x, y in pts]
    return ', '.join(k for k, f in zip('กขคงจ', options) if [f(x, y) for x, y in pts] == same) or 'ไม่มี'
