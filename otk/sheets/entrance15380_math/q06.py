"""ข้อ 6 — f = 2x√x − 4√x + c, so f(4) − f(0) = 16 − 8.

``check`` adds the slope up after putting x = t²."""
PARAMS = {'a': 3, 'b': 2, 'end': 4}
ANSWER = 8
VARIANTS = [{'end': 9}, {'b': 1}]


def solve(a=3, b=2, end=4):
    r = end ** 0.5
    return 2 * a * r ** 3 / 3 - 2 * b * r


def check(a=3, b=2, end=4):
    # (at − b/t) · 2t dt = (2at² − 2b) dt, exact with Simpson's rule
    r = end ** 0.5
    return r / 6 * (-2 * b + 4 * (2 * a * r * r / 4 - 2 * b) + 2 * a * r * r - 2 * b)
