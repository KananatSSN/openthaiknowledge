"""ข้อ 35 — halving halves the mean and quarters the variance: 5 and 1.

``check`` halves data with this mean and deviation."""
PARAMS = {'mean': 10, 's': 2}
ANSWER = '5, 1'
VARIANTS = [{'s': 4}, {'mean': 20}]


def solve(mean=10, s=2):
    return f'{mean / 2:g}, {s * s / 4:g}'


def check(mean=10, s=2):
    data = [(mean + e * s) / 2 for e in (1, -1) * 5]
    m = sum(data) / 10
    return f'{m:g}, {sum((x - m) ** 2 for x in data) / 10:g}'
