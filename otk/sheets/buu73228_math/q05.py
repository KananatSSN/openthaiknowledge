"""ข้อ 2.3 — y = |t − 1|, x = t − 3: t = x + 3, so y = |x + 2|, a V with its corner at (−2, 0) and y-intercept 2.

A sketch; recorded as (corner, y-intercept) for y = |t − p|, x = t − q. ``check`` samples the curve."""

PARAMS = {'p': 1.0, 'q': 3.0}
ANSWER = ((-2.0, 0.0), 2.0)
VARIANTS = [{'p': 0.0}, {'q': -1.0}, {'p': 4.0, 'q': 2.0}]
TOL = 1e-9
NOTE = 'A sketch, with no printed answer; recorded as the key features that fix it.'


def solve(p=1.0, q=3.0):
    return ((p - q, 0.0), abs(q - p))


def check(p=1.0, q=3.0):
    pts = [(t / 100 - q, abs(t / 100 - p)) for t in range(-10000, 10001)]
    corner = min(pts, key=lambda xy: xy[1])
    yint = next(y for x, y in pts if abs(x) < 1e-9)
    return ((round(corner[0], 9), corner[1]), yint)
