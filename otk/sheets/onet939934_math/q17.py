"""ข้อ 17 — c = −5, a + b = 5, 4a + 2b = 8: P(x) = −x² + 6x − 5, greatest at x = 3 (hundred).

``check`` interpolates the profit from the three given values."""
PARAMS = {'p2': 3}                              # profit for 200 items, thousand baht
ANSWER = 300
VARIANTS = [{'p2': 4}]                          # a = −1/2, b = 5.5
OPTIONS = (300, 320, 350, 360, 400)


def solve(p2=3):
    c = -5
    a = (p2 - c - 2 * (0 - c)) / 2
    b = -c - a
    return -b / (2 * a) * 100


def check(p2=3):
    def profit(x):                              # through (0, −5), (1, 0), (2, p2)
        return -5 * (x - 1) * (x - 2) / 2 + p2 * x * (x - 1) / 2
    return max(range(0, 1001), key=lambda n: profit(n / 100))
