"""ข้อ 103 — The k-th term is 2k, so n(n + 1) = 2550, n = 50 and the ratio is n²/(n(n + 1)) = 50/51.

``check`` adds the logarithms for a = 2; S is the given sum."""
from math import log

PARAMS = {'S': 2550}
ANSWER = 50 / 51
VARIANTS = [{'S': 420}]


def solve(S=2550):
    n = round((-1 + (1 + 4 * S) ** 0.5) / 2)
    assert n * (n + 1) == S
    return n / (n + 1)


def check(S=2550):
    a, total, n = 2.0, 0, 0
    while total < S - 1e-6:
        n += 1
        total += log(a * a) / log(a ** (1 / n))
    assert abs(total - S) < 1e-6
    return sum(range(1, 2 * n, 2)) / sum(range(2, 2 * n + 1, 2))
