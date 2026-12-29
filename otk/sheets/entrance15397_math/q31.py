"""ข้อ 31 — f(x) = x³ − x² + 2: the point fixes the curve, so 1 is wrong, and the relative minimum is 50/27, so 3 is wrong too.

``check`` adds up the slope from x = 0 and looks for the turning points. (The key names 3 only.)"""
PARAMS = {'y0': 2}                              # the curve passes through (0, y0)
ANSWER = '1, 3'
VARIANTS = [{'y0': 0.1}]


def solve(y0=2):
    top, low = y0, y0 - 4 / 27
    t = (False, top == 2, low < 0, low < top)
    return ', '.join(str(i) for i, v in enumerate(t, 1) if not v)


def check(y0=2):
    n = 3000

    def slope(x):
        return 3 * x * x - 2 * x
    y, v = y0, [y0]
    for k in range(n):                          # Simpson's rule is exact for a quadratic slope
        a, b = k / n, (k + 1) / n
        y += (slope(a) + 4 * slope((a + b) / 2) + slope(b)) / (6 * n)
        v.append(y)
    low = min(v)
    left = y0 - (slope(-0.01) + 4 * slope(-0.005) + slope(0)) / 600
    top = y0 if left < y0 > v[1] else None
    t = (False, top == 2, low < 0, low < top)   # one value of the constant fits, so the curve is known
    return ', '.join(str(i) for i, x in enumerate(t, 1) if not x)
