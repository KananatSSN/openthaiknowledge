"""ข้อ 24 — P₄₀ is the 10th score, 7, and P₂₀ the 5th, 4; scores from 4 up to below 7 belong to 6 students.

Percentiles stand at k(n + 1)/100. ``dots`` are the dots over 0–10. ``check`` writes out the scores."""
import statistics

PARAMS = {'dots': (0, 1, 0, 2, 2, 0, 4, 6, 2, 3, 4)}
ANSWER = 6
VARIANTS = [{'dots': (0, 1, 0, 3, 3, 0, 5, 4, 2, 3, 3)}, {'dots': (1, 0, 1, 2, 3, 2, 4, 3, 2, 3, 3)},
            {'dots': (0, 0, 4, 2, 2, 5, 3, 2, 2, 2, 2)}]


def solve(dots=(0, 1, 0, 2, 2, 0, 4, 6, 2, 3, 4)):
    def score(k):
        for s, d in enumerate(dots):
            if k <= d:
                return s
            k -= d
    assert sum(dots) == 24                       # positions 10 and 5 are whole
    return sum(dots[score(5):score(10)])


def check(dots=(0, 1, 0, 2, 2, 0, 4, 6, 2, 3, 4)):
    data = [s for s, d in enumerate(dots) for _ in range(d)]
    p = statistics.quantiles(data, n=100)
    return sum(p[19] <= s < p[39] for s in data)
