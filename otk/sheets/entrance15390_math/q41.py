"""ข้อ 41 — (1) the line is fitted to foretell Y; (2) new families change the line.

``check`` fits lines to a set of eight families and to fifteen."""
PARAMS = {'on_line': False}                     # do the 7 new families lie on the old line
ANSWER = 'ไม่มี'
VARIANTS = [{'on_line': True}]


def _label(*truth):
    return ', '.join(n for n, t in zip(('(1)', '(2)'), truth) if t) or 'ไม่มี'


def solve(on_line=False):
    return _label(False, on_line)


def _fit(xs, ys):
    n, sx, sy = len(xs), sum(xs), sum(ys)
    b = (n * sum(x * y for x, y in zip(xs, ys)) - sx * sy) / (n * sum(x * x for x in xs) - sx * sx)
    return b, (sy - b * sx) / n


def check(on_line=False):
    X = [1, 5, 9, 14, 20, 26, 33, 40]
    Y = [0.636 * x + 0.545 + e for x, e in zip(X, (1, -1, 0.5, -2, 2, -0.5, 1, -1))]
    b, a = _fit(X, Y)
    back, _ = _fit(Y, X)                        # the line that foretells X
    new_x = [2, 7, 12, 18, 24, 30, 38]
    new_y = [b * x + a + (0 if on_line else 0.1 * x - 1) for x in new_x]
    b2, a2 = _fit(X + new_x, Y + new_y)
    return _label(abs(back - 1 / b) < 1e-9, abs(b2 - b) < 1e-9 and abs(a2 - a) < 1e-9)
