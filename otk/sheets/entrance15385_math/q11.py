"""ข้อ 11 — (x − 2)²/9 + (y + 3)²/4 = 1: the major axis is 6 and lies along X.

``check`` finds how far the curve reaches from its centre."""
PARAMS = {'k': 61}
ANSWER = '2'
VARIANTS = [{'k': 98}]


def solve(k=61):
    r = 16 + 81 - k                             # 4(x − 2)² + 9(y + 3)² = r
    return '4' if r < 0 else '2' if r == 36 else 'ไม่มี'


def check(k=61):
    def f(x, y):
        return 4 * x * x + 9 * y * y - 16 * x + 54 * y + k
    pts = [(x / 20, y / 20) for x in range(-200, 201) for y in range(-200, 201) if f(x / 20, y / 20) <= 0]
    if not pts:
        return '4'
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    w, h = max(xs) - min(xs), max(ys) - min(ys)
    truth = ((max(xs) + min(xs), max(ys) + min(ys)) == (-4, 6), abs(max(w, h) - 6) < 1e-9, h > w, False)
    return ', '.join(str(i) for i, t in enumerate(truth, 1) if t) or 'ไม่มี'
