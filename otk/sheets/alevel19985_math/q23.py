"""ข้อ 23 — The five values sum to 60 and the four left sum to 48, so x = 12.

``check`` leaves out each value in turn."""
import statistics

PARAMS = {'data': (4, 8, 12, 16, 20), 'mean': 12}
ANSWER = 12
VARIANTS = [{'mean': 13}, {'mean': 11}, {'data': (4, 5, 9, 10, 12), 'mean': 9}]


def solve(data=(4, 8, 12, 16, 20), mean=12):
    return sum(data) - mean * (len(data) - 1)


def check(data=(4, 8, 12, 16, 20), mean=12):
    return next(x for i, x in enumerate(data) if statistics.mean(data[:i] + data[i + 1:]) == mean)
