"""ข้อ 17 — y = a(x + 2)(x − 4) has the least value −9a = −18, so a = 2: y = 2x² − 4x − 16.

``check`` tests the options; low is the −18."""
PARAMS = {'low': -18}
ANSWER = 'y = 2x² − 4x − 16'
VARIANTS = [{'low': -27}]


def solve(low=-18):
    return {1: 'y = x² − 2x − 8', 2: 'y = 2x² − 4x − 16', 3: 'y = 3x² − 6x − 24'}[-low // 9]


def check(low=-18):
    options = {'y = x² − 2x − 8': (1, -2, -8), 'y = 2x² − 4x − 16': (2, -4, -16), 'y = 3x² − 6x − 24': (3, -6, -24), 'y = 8 + 2x − x²': (-1, 2, 8)}
    good = []
    for name, (a, b, c) in options.items():
        def f(x):
            return a * x * x + b * x + c
        if f(-2) == f(4) == 0 and min(f(k / 8) for k in range(-80, 81)) == low:
            good.append(name)
    return ', '.join(good) or 'ไม่มี'
