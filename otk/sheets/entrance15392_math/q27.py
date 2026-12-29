"""ข้อ 27 — f′(x) = x²/2 − x − 1/2 and f(−1) = 0 give x³/6 − x²/2 − x/2 + 1/6.

``check`` tests the value, slope and second difference of each option."""
PARAMS = {'m': 1}                               # the slope at (−1, 0)
ANSWER = '3'
VARIANTS = [{'m': 2}]


def solve(m=1):
    c = m - 3 / 2
    d = 1 / 6 + 1 / 2 + c
    return '3' if abs(c + 1 / 2) < 1e-12 and abs(d - 1 / 6) < 1e-12 else 'ไม่มี'


def check(m=1):
    opts = (lambda x: x * x / 2 - x - 1 / 2, lambda x: x * x / 2 - x + 3 / 2,
         lambda x: x ** 3 / 6 - x * x / 2 - x / 2 + 1 / 6, lambda x: x ** 3 - x * x / 2 - 3 * x / 2 - 13 / 6)
    h = 1e-3

    def ok(f):
        return (abs(f(-1)) < 1e-9 and abs((f(-1 + h) - f(-1 - h)) / (2 * h) - m) < 1e-4
                and all(abs(f(x + 1) - 2 * f(x) + f(x - 1) - (x - 1)) < 1e-9 for x in (-2, 0, 3)))
    return ', '.join(str(i) for i, f in enumerate(opts, 1) if ok(f)) or 'ไม่มี'
