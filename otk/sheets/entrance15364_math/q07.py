"""ข้อ 7 — a + b = 15 and b − a = 12, so the coefficient is 12/15.

``check`` tries halves for a."""
PARAMS = {'mid': (4, 5, 6), 'mean': 6, 'dev': 3}
ANSWER = 0.8
VARIANTS = [{'dev': 2.6}, {'dev': 3.4}]


def solve(mid=(4, 5, 6), mean=6, dev=3):
    n = len(mid) + 2
    return (n * dev - sum(abs(m - mean) for m in mid)) / (n * mean - sum(mid))


def check(mid=(4, 5, 6), mean=6, dev=3):
    n = len(mid) + 2
    for k in range(-100, 2 * mid[0] + 1):
        data = (k / 2, *mid, n * mean - sum(mid) - k / 2)
        if abs(sum(abs(x - mean) for x in data) / n - dev) < 1e-9:
            return (data[-1] - data[0]) / (data[-1] + data[0])
