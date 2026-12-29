"""ข้อ 12 — 3x² + 7xy − 7xy − 4y² = 12 is x²/4 − y²/3 = 1.

``check`` multiplies B A Bᵗ out for many points and sees which axes the curve meets."""
PARAMS = {'d': -4}                              # the corner entry
ANSWER = '3'
VARIANTS = [{'d': 4}, {'d': 2}]


def solve(d=-4):
    if d < 0:
        return '3'
    return '1' if d > 3 else '2'                # half-axes √(12/3) and √(12/d)


def check(d=-4):
    def v(x, y):
        r = (3 * x - 7 * y, 7 * x + d * y)      # B A
        return r[0] * x + r[1] * y
    far = 1e3
    x_axis, y_axis = v(far, 0) > 12, v(0, far) > 12
    if x_axis and not y_axis:
        return '3'
    if y_axis and not x_axis:
        return '4'

    def end(dx, dy):
        lo, hi = 0.0, far
        for _ in range(100):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if v(m * dx, m * dy) < 12 else (lo, m)
        return lo
    return '1' if end(1, 0) > end(0, 1) else '2'
