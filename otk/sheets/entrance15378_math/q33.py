"""ข้อ 33 — the mode makes b = 12 and the mean makes a = 9; the sum of distances is least at the median, (9 + 12)/2.

Every c from 9 to 12 gives the same least sum, so all four options do; the median is recorded.
``check`` finds the whole stretch of best c and takes its middle."""
PARAMS = {'known': (2, 4, 6, 7, 12, 12, 12, 19), 'mean': 9.5}
ANSWER = 10.5
VARIANTS = [{'mean': 9.4}, {'known': (2, 4, 6, 7, 14, 14, 14, 19), 'mean': 10.2}]


def solve(known=(2, 4, 6, 7, 12, 12, 12, 19), mean=9.5):
    b = max(known, key=known.count)
    a = 10 * mean - sum(known) - b
    data = sorted((*known, a, b))
    return round((data[4] + data[5]) / 2, 9)


def check(known=(2, 4, 6, 7, 12, 12, 12, 19), mean=9.5):
    b = max(known, key=known.count)
    a = next(k for k in range(-50, 51) if abs(sum(known) + b + k - 10 * mean) < 1e-9)
    sums = {c / 4: sum(abs(x - c / 4) for x in (*known, a, b)) for c in range(0, 81)}
    best = [c for c, s in sums.items() if s == min(sums.values())]
    return (best[0] + best[-1]) / 2
