"""ข้อ 35 — ก 0.02 · 10 = 0.2; ข an equation that estimates Y from X is not for estimating X from Y.

``check`` puts numbers in for ก, and for ข fits both lines to made-up marks to see that they differ."""
PARAMS = {'rise': 0.2, 'way': 'x from y'}
ANSWER = 'ก'
VARIANTS = [{'rise': 0.02}, {'way': 'y from x'}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(rise=0.2, way='x from y'):
    return _label(abs(0.02 * 10 - rise) < 1e-9, way == 'y from x')


def check(rise=0.2, way='x from y'):
    def line(x):
        return 0.02 * x + 2.7
    first = all(abs(line(x + 10) - line(x) - rise) < 1e-9 for x in range(40))
    # scatter that keeps the line of y on x: y = line(x) ± 0.1 at each x
    pts = [(x, line(x) + e) for x in range(0, 41, 5) for e in (0.1, -0.1)]
    n, sx, sy = len(pts), sum(x for x, _ in pts), sum(y for _, y in pts)
    sxy, sxx, syy = (sum(f(p) for p in pts) for f in (lambda p: p[0] * p[1], lambda p: p[0] ** 2, lambda p: p[1] ** 2))
    if way == 'x from y':
        m = (n * sxy - sx * sy) / (n * syy - sy ** 2)
        second = abs(sx / n + m * (3 - sy / n) - 15) < 1e-6
    else:
        m = (n * sxy - sx * sy) / (n * sxx - sx ** 2)
        second = abs(sy / n + m * (15 - sx / n) - 3) < 1e-6
    return _label(first, second)
