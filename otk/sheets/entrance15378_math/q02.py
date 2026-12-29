"""ข้อ 2 — h(−2) = 1 and f⁻¹(1) = 4; f⁻¹(−2) = 5/2 and h(5/2) = 2.

``check`` looks up the numbers f sends to each value."""
PARAMS = {'c': 7, 'x': -2}
ANSWER = 6
VARIANTS = [{'x': 1}, {'c': 1}]


def _h(x):
    return 2 * x + 5 if x < 0 else 2 * x - 3


def solve(c=7, x=-2):
    return (_h(x) + c) / 2 + _h((x + c) / 2)


def check(c=7, x=-2):
    def undo(y):
        return next(k / 4 for k in range(-400, 401) if 2 * k / 4 - c == y)
    return undo(_h(x)) + _h(undo(x))
