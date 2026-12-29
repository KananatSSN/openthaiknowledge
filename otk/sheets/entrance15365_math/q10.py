"""ข้อ 10 — A is x < −3 or x > 4 and B is 2 < |x| < 4, so A ∩ B = (−4, −3).

``check`` tests fine steps against the four intervals."""
PARAMS = {'m': 12}
ANSWER = '1'
VARIANTS = [{'m': 6}]
_I = ((-5, -3), (-3, -1), (1, 3), (3, 5))


def solve(m=12):
    # x² − x − m > 0
    root = (1 + (1 + 4 * m) ** 0.5) / 2
    parts = [(-4, min(-2, 1 - root)), (max(2, root), 4)]
    parts = [(p, q) for p, q in parts if p < q]
    return ', '.join(str(i) for i, (a, b) in enumerate(_I, 1) if all(a <= p and q <= b for p, q in parts)) or 'ไม่มี'


def check(m=12):
    xs = [k / 40 for k in range(-400, 401) if m + k / 40 - (k / 40) ** 2 < 0 and abs(3 - abs(k / 40)) < 1]
    return ', '.join(str(i) for i, (a, b) in enumerate(_I, 1) if all(a < x < b for x in xs)) or 'ไม่มี'
