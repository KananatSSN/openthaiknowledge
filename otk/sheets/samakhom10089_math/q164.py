"""ข้อ 164 — 11 is the only possible common divisor: (m, n) = (121, 110) or (55, 22); these give k = 1 and k = 1, 2, 3, 5.

``check`` searches all m, n and a; N replaces 2541."""
from math import gcd

PARAMS = {'N': 2541}
ANSWER = (1, 2, 3, 5)
VARIANTS = [{'N': 1125}]


def solve(N=2541):
    found = set()
    for d in range(1, N + 1):
        if d * d < N and N % d == 0 and (N // d - d) % 2 == 0:
            m, n = (N // d + d) // 2, (N // d - d) // 2
            if gcd(m, n) > 1:
                # m² − n − k(n² − m) = (k + 1)a
                k = 1
                while m * m - n - k * (n * n - m) > 0:
                    if (m * m - n - k * (n * n - m)) % (k + 1) == 0:
                        found.add(k)
                    k += 1
    return tuple(sorted(found))


def check(N=2541):
    found = set()
    for n in range(1, N):
        m = round((N + n * n) ** 0.5)
        if m * m - n * n != N or gcd(m, n) == 1:
            continue
        for a in range(1, m * m - n):
            low = n * n - m + a
            if low > 0 and (m * m - n - a) % low == 0:
                found.add((m * m - n - a) // low)
    return tuple(sorted(found))
