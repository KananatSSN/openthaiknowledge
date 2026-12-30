"""ข้อ 1 — The polygon covers 47 of the 100 squares. The answer is the decimal.

``check`` counts whole and half squares row by row; y is the lower end of the left side of the small foot."""
PARAMS = {'y': 8}
ANSWER = 0.47
TOL = 1e-09
VARIANTS = [{'y': 7}]


def solve(y=8):
    p = [(0, 7), (7, 0), (9, 2), (9, 7), (8, y), (7, y), (7, 7), (6, 7), (3, 10)]
    return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(p, p[1:] + p[:1]))) / 200


def check(y=8):
    def inside(c, r):
        top = r > 7 - c and r > c - 7
        low = r < 7 or r - 7 < min(c, 6 - c)
        foot = 7 < c < 9 and 7 < r < y and r < 16 - c
        return top and c < 9 and (low or foot)
    n = sum(inside(i / 8 + 1 / 16, j / 8 + 1 / 24) for i in range(80) for j in range(80))
    return round(n / 32) / 200

