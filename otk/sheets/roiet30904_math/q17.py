"""ข้อ 17 — the top row runs 9, 10, 11, 12, 13, 14 and the bottom 5, 8, 11, 14, 17, 20: a, b, c, d, e = 10, 12, 14, 17, 20, mean 14.6.

The answer is the mean. ``check`` fills the rows from their differences."""

PARAMS = {'top': (9, None, 11, None, 13, 14), 'bottom': (5, 8, 11, None, None, None)}
ANSWER = 14.6
VARIANTS = [{'bottom': (2, 4, 6, None, None, None)}, {'top': (1, None, 5, None, 9, 11)}, {'bottom': (10, 9, 8, None, None, None)}]
TOL = 1e-9


def solve(top=(9, None, 11, None, 13, 14), bottom=(5, 8, 11, None, None, None)):
    d1 = top[5] - top[4]
    d2 = bottom[1] - bottom[0]
    vals = [top[0] + d1, top[0] + 3 * d1, bottom[0] + 3 * d2, bottom[0] + 4 * d2, bottom[0] + 5 * d2]
    return sum(vals) / 5


def check(top=(9, None, 11, None, 13, 14), bottom=(5, 8, 11, None, None, None)):
    t = list(top)
    b = list(bottom)
    for i in range(6):
        if t[i] is None:
            t[i] = t[i - 1] + (t[5] - t[4])
        if b[i] is None:
            b[i] = b[i - 1] + (b[1] - b[0])
    return (t[1] + t[3] + b[3] + b[4] + b[5]) / 5
