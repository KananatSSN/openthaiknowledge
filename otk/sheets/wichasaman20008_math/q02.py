"""ข้อ 2 — 720 = 2⁴·3²·5 and 10800 = 2⁴·3³·5²: n must carry 3³ and 5², and needs no 2. The least n is 27·25 = 675.

``check`` tries every n up to the lcm."""
import math

PARAMS = {'A': 720, 'L': 10800}
ANSWER = 675
VARIANTS = [{'A': 12, 'L': 60}, {'A': 18, 'L': 180}, {'A': 100, 'L': 3000}]


def factor(n):
    out, p = {}, 2
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def solve(A=720, L=10800):
    if L % A:
        return None
    fA, fL = factor(A), factor(L)
    n = 1
    for p, e in fL.items():
        if e > fA.get(p, 0):
            n *= p ** e
    return n


def check(A=720, L=10800):
    return next((n for n in range(1, L + 1) if A * n // math.gcd(A, n) == L), None)
