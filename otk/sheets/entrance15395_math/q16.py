"""ข้อ 16 — y′ = 2 + 6/x³ = 8 at x = 1; the normal y + 1 = −(x − 1)/8 meets x = y² again at y = −7.

``check`` takes the slope by a difference and tests the options."""
PARAMS = {'k': 3}                               # y = (2x³ − k)/x²
ANSWER = '4'
VARIANTS = [{'k': 1}]


def solve(k=3):
    y0, m = 2 - k, 2 + 2 * k
    y = -m - y0
    return {(-1, 2): '1', (-1, -4): '2', (-1, 5): '3', (-1, -7): '4'}.get((y0, y), 'ไม่มี')


def check(k=3):
    def f(x):
        return (2 * x ** 3 - k) / x ** 2
    h = 1e-5
    m = (f(1 + h) - f(1 - h)) / (2 * h)
    ok = [str(i) for i, (x, y) in enumerate(((4, 2), (16, -4), (25, 5), (49, -7)), 1)
          if abs(f(1) + 1) < 1e-9 and x == y * y and abs((y - f(1)) * m + x - 1) < 1e-4]
    return ', '.join(ok) or 'ไม่มี'
