"""ข้อ 38 — Each interval of length π holds one solution while kπ < 100 (log 32π > 2 already), so aₙ = min(n, 31): 496 + 69 · 31 = 2635.

``check`` counts sign changes on a fine grid."""
from math import cos, log10, pi

PARAMS = {'N': 100}
ANSWER = 2635
VARIANTS = [{'N': 50}]


def solve(N=100):
    last = int(100 / pi)
    return sum(min(n, last) for n in range(1, N + 1))


def check(N=100):
    total = count = 0
    before = False
    for k in range(N):
        for j in range(1, 1001):
            x = (k + j / 1000) * pi
            now = log10(x) > 2 * cos(x)
            count += now != before
            before = now
        total += count
    return total
