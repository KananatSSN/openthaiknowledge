"""ข้อ 41 — The line predicts y from x, not x from y, so 1 is not allowed; 2 more hundreds cost 2·2 = 4 thousand.

``check`` builds scattered data with this line and predicts both ways."""
PARAMS = {'given': 'cost'}                      # statement 1 from the cost, or from the output
ANSWER = '(2)'
VARIANTS = [{'given': 'output'}]


def _label(*truth):
    return ', '.join(n for n, t in zip(('(1)', '(2)'), truth) if t) or 'ไม่มี'


def solve(given='cost'):
    return _label(given == 'output', True)


def check(given='cost'):
    X = [1, 2, 3, 4, 5, 6]
    Y = [2 * x + 5 + e for x, e in zip(X, (1, -2, 1, 1, -2, 1))]    # errors with no trend

    def line(u, v):
        n, a, b = len(u), sum(u), sum(v)
        m = (n * sum(p * q for p, q in zip(u, v)) - a * b) / (n * sum(p * p for p in u) - a * a)
        return m, (b - m * a) / n
    m, c = line(X, Y)
    m2, c2 = line(Y, X)
    one = abs(m2 * 7 + c2 - 1) < 1e-9 if given == 'cost' else abs(m * 1 + c - 7) < 1e-9
    return _label(one, abs(m * 2 - 4) < 1e-9)
