"""ข้อ 4 — √28.89 = 3√3.21 = 3 · 1.792 = 5.376 with the table.

``check`` finds the square factor by search and compares with the true root; n is 100 times the number."""
from math import sqrt

PARAMS = {'n': 2889}
ANSWER = 21
VARIANTS = [{'n': 1240}]


def solve(n=2889):
    table = {310: 1761, 311: 1764, 312: 1766, 313: 1769, 320: 1789, 321: 1792, 322: 1794, 323: 1797,
             330: 1817, 331: 1819, 332: 1822, 333: 1825, 340: 1844, 341: 1847, 342: 1849, 343: 1852,
             350: 1871, 351: 1873, 352: 1876, 353: 1879}
    k = next(k for k in (2, 3) if n % (k * k) == 0 and n // (k * k) in table)
    return sum(map(int, str(k * table[n // (k * k)])))


def check(n=2889):
    table = {310: 1761, 311: 1764, 312: 1766, 313: 1769, 320: 1789, 321: 1792, 322: 1794, 323: 1797,
             330: 1817, 331: 1819, 332: 1822, 333: 1825, 340: 1844, 341: 1847, 342: 1849, 343: 1852,
             350: 1871, 351: 1873, 352: 1876, 353: 1879}
    for v, r in table.items():
        for k in range(2, 10):
            if v * k * k == n:
                x = k * r
                assert abs(x / 1000 - sqrt(n / 100)) < 0.002
                return x // 1000 + x // 100 % 10 + x // 10 % 10 + x % 10
    return None

