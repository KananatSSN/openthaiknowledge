"""ข้อ 30 — the spread is compared by a coefficient: 6/18 against 18/122 for the range.

``check`` compares the coefficients of variation."""
PARAMS = {'second': (60, 64, 56, 70, 52, 63)}
ANSWER = '2'
VARIANTS = [{'second': (6, 40, 9, 70, 6, 8)}, {'second': (12, 24, 18, 20, 12, 16)}]


def solve(second=(60, 64, 56, 70, 52, 63)):
    def rel(d):
        return (max(d) - min(d)) / (max(d) + min(d))
    a, b = rel((6, 12, 9, 10, 6, 8)), rel(second)
    return '3' if abs(a - b) < 1e-12 else '2' if a > b else '1'


def check(second=(60, 64, 56, 70, 52, 63)):
    def cv(d):
        m = sum(d) / len(d)
        return (sum((x - m) ** 2 for x in d) / len(d)) ** 0.5 / m
    a, b = cv((6, 12, 9, 10, 6, 8)), cv(second)
    return '3' if abs(a - b) < 1e-12 else '2' if a > b else '1'
