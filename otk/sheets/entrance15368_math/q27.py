"""ข้อ 27 — m = 1.1 and c = 3.4, so ก 8.9; ข the first equation has Σx = 10, a mean of 2.

``check`` solves by tenths and rebuilds data with these sums."""
PARAMS = {'y': 8.9, 'mean': 5.6}
ANSWER = 'ก'
VARIANTS = [{'mean': 2}, {'y': 9.8}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(y=8.9, mean=5.6):
    m = (67 - 2 * 28) / 10
    c = (28 - 10 * m) / 5
    return _label(abs(c + 5 * m - y) < 1e-9, 10 / 5 == mean)


def check(y=8.9, mean=5.6):
    (m, c), = [(i / 10, j / 10) for i in range(-100, 101) for j in range(-100, 101)
               if 5 * j + 10 * i == 280 and 10 * j + 30 * i == 670]
    xs = [0, 1, 2, 3, 4]                        # five numbers with Σx = 10 and Σx² = 30
    assert sum(xs) == 10 and sum(x * x for x in xs) == 30
    return _label(abs(m * 5 + c - y) < 1e-9, sum(xs) / 5 == mean)
