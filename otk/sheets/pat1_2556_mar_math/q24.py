"""ข้อ 24 — in order: 2 2 3 4 4 4 5 5 6 9 12 18. Median 4.5, mode 4, mean 74/12 ≈ 6.17: the mean is more than the median.

The answer lists the right choices. ``check`` counts instead of sorting."""
from fractions import Fraction
from statistics import mean, median, mode

PARAMS = {'data': (2, 4, 3, 5, 12, 5, 18, 6, 4, 2, 9, 4)}
ANSWER = (2,)
VARIANTS = [{'data': (1, 2, 3, 4, 5, 5)}, {'data': (1, 9, 9, 9, 10, 10)}, {'data': (2, 4, 4, 4, 6)}]


def judge(avg, med, top):
    return tuple(i for i, v in enumerate((med < top, avg > med, avg == med, top > avg), 1) if v)


def solve(data):
    values = [Fraction(v) for v in data]
    return judge(mean(values), median(values), mode(values))


def check(data):
    n = len(data)
    # the k-th smallest is the least value with at least k numbers up to it
    kth = lambda k: min(v for v in data if sum(w <= v for w in data) >= k)
    return judge(Fraction(sum(data), n), Fraction(kth((n + 1) // 2) + kth(n // 2 + 1), 2), max(set(data), key=data.count))
