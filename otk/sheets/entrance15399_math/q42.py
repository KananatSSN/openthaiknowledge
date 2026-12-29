"""ข้อ 42 — The first class is open, so the median is used: 2999.5 + (10/25)·2000 = 3799.50 (printed as 3799).

``check`` spreads the 50 salaries over their classes."""
PARAMS = {'open': True}                         # the first class has no lower end
ANSWER = '3'
VARIANTS = [{'open': False}]


def solve(open=True):
    median = 2999.5 + (25 - 15) / 25 * 2000
    mean = (5 * 1499.5 + 10 * 2499.5 + 25 * 3999.5 + 10 * 5499.5) / 50
    return '3' if open and int(median) == 3799 else '1' if mean == 3749.5 else '4'


def check(open=True):
    x = []
    for a, b, f in ((999.5, 1999.5, 5), (1999.5, 2999.5, 10), (2999.5, 4999.5, 25), (4999.5, 5999.5, 10)):
        x += [a + (b - a) * (k + 0.5) / f for k in range(f)]
    if open:                                    # the first five may be anywhere below: the median stays, the mean does not
        y = [0] * 5 + x[5:]
        m = (sorted(y)[24] + sorted(y)[25]) / 2
        return '3' if m == (x[24] + x[25]) / 2 and abs(m - 3799) < 1 and sum(y) != sum(x) else '4'
    return '1' if abs(sum(x) / 50 - 3749.5) < 1e-6 else '4'
