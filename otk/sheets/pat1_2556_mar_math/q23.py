"""ข้อ 23 — six years later the mean is 40 and the s.d. still 8. Two more people aged 40 keep the mean; the variance is
6·64/8 = 48: √48/40 = √3/10.

There are ``n`` people with (mean, s.d.) ``start``, then ``years`` pass and ``more`` people of the mean age join. ``check``
builds the ages."""
import math

PARAMS = {'n': 6, 'start': (34, 8), 'years': 6, 'more': 2}
ANSWER = math.sqrt(3) / 10
VARIANTS = [{'years': 0}, {'more': 6}, {'n': 4, 'start': (20, 5), 'years': 5}]


def solve(n, start, years, more):
    return start[1] * math.sqrt(n / (n + more)) / (start[0] + years)


def check(n, start, years, more):
    ages = [start[0] + start[1] * (1 if k % 2 else -1) + years for k in range(n)]       # n is even
    ages += [sum(ages) / n] * more
    mean = sum(ages) / len(ages)
    return math.sqrt(sum((a - mean) ** 2 for a in ages) / len(ages)) / mean
