"""ข้อ 23 — s² is 20, 12 and 8, and s/x̄ is 2, √6 and √8, so the order is sets 1, 2, 3.

The means are given and differ, so the spread is compared by the coefficient of variation, as the worksheet key
does; s alone would give 3, 2, 1. Set 1 has 8 values (its last one is misprinted x₅).
``sets`` holds (n, Σ(x − x̄)², x̄²). ``check`` builds data and measures it."""
import statistics

PARAMS = {'sets': ((8, 140, 5), (10, 108, 2), (15, 112, 1))}
ANSWER = (1, 2, 3)
VARIANTS = [{'sets': ((8, 140, 2), (10, 108, 5), (15, 112, 1))}, {'sets': ((8, 140, 5), (10, 108, 9), (15, 112, 16))},
            {'sets': ((6, 45, 1), (5, 36, 3), (11, 40, 2))}]


def solve(sets=PARAMS['sets']):
    cv2 = [total / (n - 1) / mean2 for n, total, mean2 in sets]
    return tuple(i + 1 for i in sorted(range(3), key=lambda i: cv2[i]))


def check(sets=PARAMS['sets']):
    def cv(n, total, mean2):
        mean, t = mean2 ** 0.5, (total / 2) ** 0.5
        data = [mean] * (n - 2) + [mean - t, mean + t]
        return statistics.stdev(data) / statistics.fmean(data)
    return tuple(i for _, i in sorted((cv(*s), i) for i, s in enumerate(sets, 1)))
