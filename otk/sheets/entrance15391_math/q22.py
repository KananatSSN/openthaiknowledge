"""ข้อ 22 — f′(x) = 2x + 2 and f(x) = (x + 1)²; f(0) = 1, not 0.

``check`` rebuilds the curve from (1, 4) with second difference 2."""
PARAMS = {'y1': 4}                              # f(1)
ANSWER = '1'
VARIANTS = [{'y1': 3}]


def solve(y1=4):
    d = y1 - 3                                  # f = x² + 2x + d
    t = (d == 0, d == 1, True, True)
    return ', '.join(str(i) for i, v in enumerate(t, 1) if not v)


def check(y1=4):
    def slope(x):
        return 4 + 2 * (x - 1)

    def f(x):
        return y1 + (x - 1) * (slope(1) + slope(x)) / 2
    X = [k / 4 for k in range(-40, 41)]
    t = (f(0) == 0, f(-1) == 0 and slope(-1) == 0, all(slope(x) > 0 for x in X if x > 1), all(slope(x) < 0 for x in X if x < -1))
    return ', '.join(str(i) for i, v in enumerate(t, 1) if not v)
