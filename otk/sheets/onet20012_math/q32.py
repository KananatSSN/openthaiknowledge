"""ข้อ 32 — Q₁ = 120 and Q₃ = 130, so the fences are 105 and 145; 149 + 151 = 300.

Quartiles stand at r(n + 1)/4. ``check`` uses the statistics module."""
import statistics

PARAMS = {'data': (116, 117, 120, 120, 121, 123, 124, 124, 125, 128, 129, 130, 133, 149, 151)}
ANSWER = 300
VARIANTS = [{'data': (90, 117, 120, 120, 121, 123, 124, 124, 125, 128, 129, 130, 133, 140, 151)},
            {'data': (116, 117, 120, 120, 121, 123, 124, 124, 125, 128, 129, 130, 133, 139, 160)},
            {'data': (80, 85, 118, 119, 121, 123, 124, 124, 125, 128, 129, 131, 133, 134, 135)}]


def solve(data=PARAMS['data']):
    assert len(data) == 15                       # the quartiles are the 4th and 12th values
    q1, q3 = data[3], data[11]
    return sum(x for x in data if 2 * x < 5 * q1 - 3 * q3 or 2 * x > 5 * q3 - 3 * q1)


def check(data=PARAMS['data']):
    q1, _, q3 = statistics.quantiles(data, n=4)
    middle = (q1 + q3) / 2
    return sum(x for x in data if abs(x - middle) > 2 * (q3 - q1))
