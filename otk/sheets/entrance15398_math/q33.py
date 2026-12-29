"""ข้อ 33 — The partial sums in 3 are −ln(n + 1). 1 adds to 1, the sum in 2 from n = 1 is a, and 2/n breaks 4.

``check`` adds terms."""
from math import log

PARAMS = {'start': 1}                           # the sum in statement 2 starts here
ANSWER = '3'
VARIANTS = [{'start': 0}]


def solve(start=1):
    return '3' if start == 1 else '2, 3'


def check(start=1):
    def s(f, a, n):
        return sum(f(k) for k in range(a, n + 1))
    one = abs(s(lambda n: 0.5 ** n, 1, 100) - s(lambda n: 0.5 ** n, 1, 200)) > 1e-6
    two = all(abs(s(lambda n, a=a: (a / (1 + a)) ** n, start, 2000) - 1 - a) < 1e-9 for a in (0.5, 1, 7))
    three = abs(s(lambda n: log(n / (n + 1)), 1, 2000) - s(lambda n: log(n / (n + 1)), 1, 20000)) > 1
    four = all(0 <= 2 / n <= 1 / n for n in range(1, 50))
    return ', '.join(str(i) for i, v in enumerate((one, two, three, four), 1) if v)
