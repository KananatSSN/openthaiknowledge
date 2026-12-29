"""ข้อ 27 — near 1, h = x² + x + 2 → 4, but h(1) = 2 · 0 = 0.

``check`` evaluates h close to 1."""
PARAMS = {'m': 1}                               # g(x) = x³ + mx − (1 + m), so g(1) = 0
ANSWER = '4'
VARIANTS = [{'m': -3}]


def solve(m=1):
    # g/(x − 1) = x² + x + 1 + m
    limit = 3 + m
    return {(True, 0): '1', (True, 4): '2', (False, 0): '3', (False, 4): '4'}.get((limit == 0, limit), 'ไม่มี')


def check(m=1):
    def h(x):
        g = x ** 3 + m * x - (1 + m)
        return 2 * g if x == 1 else g / (x - 1)
    near = [h(1 + e) for e in (1e-6, -1e-6)]
    assert abs(near[0] - near[1]) < 1e-4
    limit = round(sum(near) / 2, 6)
    truth = ((True, 0), (True, 4), (False, 0), (False, 4))
    return ', '.join(str(i) for i, t in enumerate(truth, 1) if t == (abs(h(1) - limit) < 1e-6, limit)) or 'ไม่มี'
