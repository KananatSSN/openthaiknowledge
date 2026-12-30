"""ข้อ 8 — 20,050,000. The answer is the option number.

``check`` counts the digits; o lists the place values."""
PARAMS = {'o': [10000, 100000, 1000000, 10000000, 100000000]}
ANSWER = 4
VARIANTS = [{'o': [100000, 1000000, 10000000, 100000000, 10000]}]


def solve(o=[10000, 100000, 1000000, 10000000, 100000000]):
    n = 2005 * 100 ** 2
    return next(k for k, p in enumerate(o, 1) if 1 <= n // p < 10)


def check(o=[10000, 100000, 1000000, 10000000, 100000000]):
    text = '2005' + '00' * 2
    return next(k for k, p in enumerate(o, 1) if len(str(p)) == len(text))

