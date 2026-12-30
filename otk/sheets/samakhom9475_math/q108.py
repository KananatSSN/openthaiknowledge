"""ข้อ 108 — The method makes Σ(y − ŷ)², the sum of squared errors of the estimates, as small as possible.

``check`` finds the least sum of squares for sample data by steps and compares the options; model = 'constant' fits ŷ = c."""
PARAMS = {'model': 'line'}
ANSWER = '4'
VARIANTS = [{'model': 'constant'}]


def solve(model='line'):
    # for a constant the best value is the mean, so option 3 is the same number
    return '4' if model == 'line' else '3, 4'


def check(model='line'):
    data = ((1, 1), (2, 1), (3, 2), (4, 2), (5, 3))
    m = c = 0.0
    for _ in range(20000):
        if model == 'line':
            m -= 0.01 * sum((m * x + c - y) * x for x, y in data)
        c -= 0.01 * sum(m * x + c - y for x, y in data)
    least = sum((y - m * x - c) ** 2 for x, y in data)
    mean = sum(y for _, y in data) / 5
    options = {'1': sum(x * x for x, _ in data) * sum(y * y for _, y in data), '2': sum((y - x) ** 2 for x, y in data),
               '3': sum((y - mean) ** 2 for _, y in data), '4': least}
    return ', '.join(k for k, v in options.items() if abs(v - least) < 1e-6)
