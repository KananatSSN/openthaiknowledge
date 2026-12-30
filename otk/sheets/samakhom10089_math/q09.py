"""ข้อ 9 — y = Σ log a_n = log(log 2002/log 2), so 10^y = log₂ 2002.

``check`` adds up the terms as printed; N is the last n."""
from math import log, log10

PARAMS = {'N': 2001}
ANSWER = log(2002) / log(2)
VARIANTS = [{'N': 1023}]


def solve(N=2001):
    return log(N + 1) / log(2)


def check(N=2001):
    y = 0
    for n in range(2, N + 1):
        a = log(n + 1) / log(n)
        y += 1 / (log(10) / log(a))
    assert log10(10 ** y) > 0
    return 10 ** y
