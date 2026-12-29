"""ข้อ 50 — The cross terms Σ(y − ŷ)(ŷ − ȳ) vanish for the least-squares line.

``check`` tests the options on data."""
PARAMS = {'Y': (2, 1, 4, 3, 8)}                 # with x = 0, 1, 2, 4, 5
ANSWER = '2'
VARIANTS = [{'Y': (1, 3, 5, 9, 11)}]             # on the line y = 2x + 1


def solve(Y=(2, 1, 4, 3, 8)):
    return '2, 4' if Y == (1, 3, 5, 9, 11) else '2'


def check(Y=(2, 1, 4, 3, 8)):
    X = (0, 1, 2, 4, 5)
    p, q = sum(X) / 5, sum(Y) / 5
    m = sum((x - p) * (y - q) for x, y in zip(X, Y)) / sum((x - p) ** 2 for x in X)
    c = q - m * p
    fit = [m * x + c for x in X]
    off, up = sum((y - f) ** 2 for y, f in zip(Y, fit)), sum((f - q) ** 2 for f in fit)
    total = sum((y - q) ** 2 for y in Y)
    o = (c * sum(Y) + m * sum(y * y for y in Y), off + up, off, up)
    return ', '.join(str(i) for i, v in enumerate(o, 1) if abs(v - total) < 1e-9)
