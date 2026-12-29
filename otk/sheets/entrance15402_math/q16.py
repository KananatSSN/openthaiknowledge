"""ข้อ 16 — A geometric series with |r| ≥ 1 has no sum. The others are the usual facts, with Σ1/n as the example for 4.

``check`` works with partial sums."""
from math import log

PARAMS = {'small': False}                       # statement 2 only for |r| < 1
ANSWER = '2'
VARIANTS = [{'small': True}]


def solve(small=False):
    return 'ไม่มี' if small else '2'


def check(small=False):
    seqs = (lambda n: 1 / n, lambda n: 0.5 ** n, lambda n: (-0.9) ** n, lambda n: 2, lambda n: (-1) ** n)

    def s(f, n):
        return sum(f(k) for k in range(1, n + 1))
    one = all(abs(s(f, 200) - s(f, 199) - f(200)) < 1e-9 for f in seqs)
    ratios = (0.5, -0.9) if small else (0.5, -0.9, 1, -1, 1.5)
    two = all(abs(s(lambda k, r=r: r ** (k - 1), 400) - s(lambda k, r=r: r ** (k - 1), 401)) < 1e-9 for r in ratios)
    three = all(abs(f(400)) < 1e-9 for f in seqs if abs(s(f, 800) - s(f, 399)) < 1e-9)
    four = 1 / 4000 < 1e-3 and s(seqs[0], 4000) - s(seqs[0], 2000) > log(2) - 1e-3
    five = abs(1 / 10 ** 9 - 1 / 10 ** 10) < 1e-8
    return ', '.join(str(i) for i, v in enumerate((one, two, three, four, five), 1) if not v) or 'ไม่มี'
