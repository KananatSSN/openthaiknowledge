"""ข้อ 25 — F(x) = 2 − |x − 3| has no break at 3 but a corner: slopes 1 and −1.

``check`` takes the limits close to the point."""
PARAMS = {'at': 3}
ANSWER = '(1)'
VARIANTS = [{'at': 5}]


def _label(*truth):
    return ', '.join(n for n, t in zip(('(1)', '(2)'), truth) if t) or 'ไม่มี'


def solve(at=3):
    return _label(True, at != 3)


def check(at=3):
    def big(x):
        r = x ** (1 / 3)
        return 2 - abs(r ** 3 - 3)
    h = 1e-6
    left, right = big(at - h), big(at + h)
    return _label(abs(left - right) < 1e-4, abs((left - big(at)) / -h - (right - big(at)) / h) < 1e-3)
