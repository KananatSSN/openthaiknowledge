"""ข้อ 17 — Q₃ is P₇₅ by definition and the median is P₅₀ ≤ P₆₀; the median can be below the mean, so only ก and ข hold.

``third`` and ``upper`` are the 75 and 60 of the paper. ``check`` looks for a counterexample."""
import statistics

PARAMS = {'third': 75, 'upper': 60}
ANSWER = 'ก, ข'
VARIANTS = [{'third': 70}, {'upper': 40}, {'third': 80, 'upper': 50}]


def solve(third=75, upper=60):
    return ', '.join(k for k, t in (('ก', third == 75), ('ข', upper >= 50)) if t) or 'ไม่มี'


def check(third=75, upper=60):
    samples = [list(range(1, 200)), [n * n for n in range(1, 200)], [-n * n for n in range(1, 200)],
               [1] * 150 + [2] * 49, [n ** 3 % 101 for n in range(199)]]
    ok = {'ก': True, 'ข': True, 'ค': True}
    for data in samples:
        pct = statistics.quantiles(data, n=100)
        med = statistics.median(data)
        ok['ก'] &= abs(statistics.quantiles(data, n=4)[2] - pct[third - 1]) < 1e-9
        ok['ข'] &= med <= pct[upper - 1] + 1e-9
        ok['ค'] &= med >= statistics.mean(data) - 1e-9
    return ', '.join(k for k, t in ok.items() if t) or 'ไม่มี'
