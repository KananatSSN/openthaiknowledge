"""ข้อ 8 — xy is about 24 in every column (1.8 · 13 = 23.4), so y = 24/2.4 = 10.

``check`` fits y = k/x to the five pairs and rounds."""
PARAMS = {'x': 2.4}
ANSWER = 10
VARIANTS = [{'x': 3}]


def solve(x=2.4):
    return round(24 / x)


def check(x=2.4):
    X, Y = (1.2, 1.5, 1.6, 1.8, 2), (20, 16, 15, 13, 12)
    k = sum(b / a for a, b in zip(X, Y)) / sum(1 / a ** 2 for a in X)
    return round(k / x)
