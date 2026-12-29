"""ข้อ 24 — Q₁ = 4 and Q₃ = 9, so the fences are −3.5 and 16.5 and only 20 is cut.

The answer is the tuple of values cut out. ``check`` uses the statistics module."""
import statistics

PARAMS = {'data': (0, 1, 4, 5, 5, 6, 7, 8, 9, 14, 20)}
ANSWER = (20,)
VARIANTS = [{'data': (0, 1, 4, 5, 5, 6, 7, 8, 9, 14, 16)}, {'data': (-9, 1, 4, 5, 5, 6, 7, 8, 9, 17, 20)},
            {'data': (0, 1, 6, 6, 6, 6, 7, 7, 8, 14, 20)}]


def solve(data=(0, 1, 4, 5, 5, 6, 7, 8, 9, 14, 20)):
    assert len(data) == 11                       # the quartiles are the 3rd and 9th values
    q1, q3 = data[2], data[8]
    return tuple(x for x in data if 2 * x < 2 * q1 - 3 * (q3 - q1) or 2 * x > 2 * q3 + 3 * (q3 - q1))


def check(data=(0, 1, 4, 5, 5, 6, 7, 8, 9, 14, 20)):
    q1, q2, q3 = statistics.quantiles(data, n=4)
    middle, half = (q1 + q3) / 2, 2 * (q3 - q1)  # the fences are 2 IQR from the middle of the box
    return tuple(x for x in data if abs(x - middle) > half)
