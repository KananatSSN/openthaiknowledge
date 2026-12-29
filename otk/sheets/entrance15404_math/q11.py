"""ข้อ 11 — The 10th mark is in 10–14: 9.5 + 5(10 − 7)/10 = 11.

``check`` spreads the marks over their classes."""
PARAMS = {'cum': (3, 7, 17, 19, 20)}
ANSWER = 11
VARIANTS = [{'cum': (3, 12, 17, 19, 20)}]


def solve(cum=(3, 7, 17, 19, 20)):
    half = cum[-1] / 2
    k = next(i for i, c in enumerate(cum) if c >= half)
    below = cum[k - 1] if k else 0
    return -0.5 + 5 * k + 5 * (half - below) / (cum[k] - below)


def check(cum=(3, 7, 17, 19, 20)):
    x, low = [], 0
    for k, c in enumerate(cum):
        x += [-0.5 + 5 * k + 5 * (j + 1) / (c - low) for j in range(c - low)]
        low = c
    return x[cum[-1] // 2 - 1]
