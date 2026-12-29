"""ข้อ 7 — Σ|x − a| is least at the median of the data.

``check`` tries every value on a fine grid."""
PARAMS = {'c': 5, 'n': 13}
ANSWER = 3
VARIANTS = [{'c': 4, 'n': 15}, {'c': 8, 'n': 9}]


def solve(c=5, n=13):
    return sorted(abs(c - i) for i in range(1, n + 1))[n // 2]


def check(c=5, n=13):
    data = [abs(c - i) for i in range(1, n + 1)]
    return min((sum(abs(20 * x - a) for x in data), a) for a in range(20 * max(data) + 1))[1] / 20
