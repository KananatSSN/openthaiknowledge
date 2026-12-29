"""ข้อ 31 — P₈₀ is at place 80 · 9/100 = 7.2 of 5, 6, 8, 9, 10, 12, 15, 18: 15 + 0.2 · 3 = 15.6, nearest to 15.7.

Place k(n + 1)/100. The answer is the nearest option. ``check`` uses statistics.quantiles."""
import statistics

DATA = (10, 5, 6, 9, 12, 15, 8, 18)
PARAMS = {'data': DATA, 'k': 80, 'options': (15.1, 15.4, 15.7, 16.0)}
ANSWER = 15.7
VARIANTS = [{'data': (10, 5, 6, 9, 12, 15, 8, 20)}, {'data': (10, 5, 6, 9, 12, 15, 8, 16)}]


def solve(data=DATA, k=80, options=(15.1, 15.4, 15.7, 16.0)):
    s = sorted(data)
    whole, part = divmod(k * (len(s) + 1), 100)
    value = s[whole - 1] + part / 100 * (s[whole] - s[whole - 1])
    return min(options, key=lambda v: abs(v - value))


def check(data=DATA, k=80, options=(15.1, 15.4, 15.7, 16.0)):
    value = statistics.quantiles(data, n=100, method='exclusive')[k - 1]
    return sorted((abs(v - value), v) for v in options)[0][1]
