"""ข้อ 13 — (x − 1)²/p + (y − 2)²/q = 1 with p > q: the long axis is parallel to the X axis.

``check`` finds the extent of the curve in both directions."""
PARAMS = {'p': 9, 'q': 4}
ANSWER = '2'
VARIANTS = [{'p': 4, 'q': 9}, {'p': 9, 'q': -4}]


def solve(p=9, q=4):
    if p * q > 0:
        return '2' if p > q else '1'
    return '4' if p > 0 else '3'


def check(p=9, q=4):
    def disc(a, b, d, e, f, x):                 # ax² + by² + dx + ey + f = 0 as a quadratic in y
        return e * e - 4 * b * (a * x * x + d * x + f)
    c = 4 * p + q - p * q
    X = [k / 20 for k in range(-400, 401)]
    wide = [x for x in X if disc(q, p, -2 * q, -4 * p, c, x) >= 0]
    high = [y for y in X if disc(p, q, -4 * p, -2 * q, c, y) >= 0]
    if len(wide) < 300 and len(high) < 300:     # closed
        return '2' if wide[-1] - wide[0] > high[-1] - high[0] else '1'
    return '4' if len(high) == len(X) else '3'  # every height is reached: the branches lie left and right
