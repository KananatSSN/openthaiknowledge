"""ข้อ 20 — Q₁ = 58 (6th) and Q₃ = 74 (18th), so the fences are 34 and 98; only 32 is outside.

The answer is the list of outliers. ``check`` takes the quartiles from the ``statistics`` module, whose
exclusive method uses the same r(n + 1)/4 positions."""
from statistics import quantiles

PARAMS = {'data': (32, 35, 39, 41, 57, 58, 60, 61, 61, 62, 62, 67, 67, 68, 69, 71, 71, 74, 75, 75, 78, 80, 90)}
ANSWER = (32,)
VARIANTS = [{'data': (10, 50, 52, 53, 55, 56, 58, 60, 61, 63, 95)}, {'data': (1, 2, 3, 4, 5, 6, 7)},
            {'data': (20, 21, 22, 23, 24, 25, 26, 27, 60, 61)}]


def solve(data=PARAMS['data']):
    n = len(data)

    def quartile(r):
        whole, part = divmod(r * (n + 1), 4)
        return data[whole - 1] + (data[whole] - data[whole - 1]) * part / 4

    q1, q3 = quartile(1), quartile(3)
    return tuple(x for x in data if x < q1 - 1.5 * (q3 - q1) or x > q3 + 1.5 * (q3 - q1))


def check(data=PARAMS['data']):
    q1, _, q3 = quantiles(data, n=4, method='exclusive')
    centre, reach = (q1 + q3) / 2, 2 * (q3 - q1)
    return tuple(x for x in data if abs(x - centre) > reach)
