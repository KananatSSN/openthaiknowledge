"""ข้อ 3 — 10/5 < x/y < 100/1 and 10 + 1 < x + y² < 100 + 25. y²/x lies between 1/100 and 5/2, x − y between 5 and 99.

``check`` tests a grid close to the ends."""
PARAMS = {'top': 5}                             # 1 < y < top
ANSWER = '(1), (3)'
VARIANTS = [{'top': 6}]


def solve(top=5):
    t = (10 / top >= 2, 1 / 100 >= 1 / 10 and top * top / 10 <= 1 / 4, 100 + top * top <= 125, 10 - top >= 9)
    return ', '.join(f'({i})' for i, v in enumerate(t, 1) if v) or 'ไม่มี'


def check(top=5):
    e = 1e-6
    X = [10 + e, 11, 40, 99, 100 - e]
    Y = [1 + e, 1.5, 3, top - 0.1, top - e]
    F = (lambda x, y: 2 < x / y < 100, lambda x, y: 1 / 10 < y * y / x < 1 / 4, lambda x, y: 11 < x + y * y < 125, lambda x, y: 9 < x - y < 95)
    return ', '.join(f'({i})' for i, f in enumerate(F, 1) if all(f(x, y) for x in X for y in Y)) or 'ไม่มี'
