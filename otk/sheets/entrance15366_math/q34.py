"""ข้อ 34 — the midpoints are 10, 15, 20, 25, 30 with 8, 8, 20, 4, 10 cases: mean 20, median 17.5 + 5 · 9/20.

``check`` reads the median off the cumulative line."""
from fractions import Fraction as F

PARAMS = {'cum': (8, 16, 36, 40, 50)}
ANSWER = '20, 19.75'
VARIANTS = [{'cum': (8, 20, 36, 40, 50)}, {'cum': (5, 15, 35, 45, 50)}]


def solve(cum=(8, 16, 36, 40, 50)):
    freq = [b - a for a, b in zip((0, *cum), cum)]
    mean = F(sum(f * (10 + 5 * i) for i, f in enumerate(freq)), cum[-1])
    i = next(i for i, c in enumerate(cum) if 2 * c >= cum[-1])
    med = F(15, 2) + 5 * i + 5 * (F(cum[-1], 2) - (cum[i] - freq[i])) / freq[i]
    return f'{float(mean):g}, {float(med):g}'


def check(cum=(8, 16, 36, 40, 50)):
    data = [10 + 5 * sum(k >= c for c in cum) for k in range(cum[-1])]
    lo, hi = 7.5, 32.5
    ends = [(7.5, 0), *((12.5 + 5 * i, c) for i, c in enumerate(cum))]
    for _ in range(100):
        x = (lo + hi) / 2
        (a, p), (b, q) = next((s, t) for s, t in zip(ends, ends[1:]) if s[0] <= x <= t[0])
        lo, hi = (x, hi) if p + (q - p) * (x - a) / (b - a) < cum[-1] / 2 else (lo, x)
    return f'{sum(data) / len(data):g}, {round(lo, 6):g}'
