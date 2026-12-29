"""ข้อ 12 — 90% of 120 is 108, which is reached exactly at the end of the class 2.15–2.34: 2.345.

``check`` spreads the pupils over their classes."""
PARAMS = {'p': 90}
ANSWER = 2.345
VARIANTS = [{'p': 80}]
_F = (15, 25, 30, 22, 16, 12)


def solve(p=90):
    n, k = p * sum(_F) / 100, 0
    while n > _F[k]:
        n -= _F[k]
        k += 1
    return 1.345 + 0.2 * k + 0.2 * n / _F[k]


def check(p=90):
    x = [1.345 + 0.2 * k + 0.2 * (j + 1) / n for k, n in enumerate(_F) for j in range(n)]
    return x[p * len(x) // 100 - 1]
