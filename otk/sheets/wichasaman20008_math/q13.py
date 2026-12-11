"""ข้อ 13 — (a − 25)(b − 25) = 1575 + 625 = 2200 = 2³·5²·11. gcd 5 needs a = 5(5 + m), b = 5(5 + 88/m) with
m | 88 and 5 + m, 5 + 88/m coprime: only m = 8 or 11, giving {65, 80}. |a − b| = 15.

ab − ka − kb = N with gcd g. ``check`` tries every a and solves for b."""
import math

PARAMS = {'k': 25, 'N': 1575, 'g': 5}
ANSWER = 15
VARIANTS = [{'k': 4, 'N': 200}, {'k': 11, 'N': 850, 'g': 2}, {'k': 29, 'N': 950, 'g': 2}]


def solve(k=25, N=1575, g=5):
    M = N + k * k
    out = set()
    for d in range(1, M + 1):             # a − k = d, b − k = M/d (both negative is impossible: then ab < …)
        if M % d == 0:
            a, b = k + d, k + M // d
            if math.gcd(a, b) == g:
                out.add(abs(a - b))
    for d in range(1, k):                 # a − k = −d, b − k = −M/d, both a, b positive
        if M % d == 0 and M // d < k:
            a, b = k - d, k - M // d
            if math.gcd(a, b) == g:
                out.add(abs(a - b))
    return out.pop() if len(out) == 1 else None


def check(k=25, N=1575, g=5):
    out = set()
    for a in range(1, N + k * k + k + 2):
        if a == k:
            continue
        num = N + k * a
        if num % (a - k) == 0:
            b = num // (a - k)
            if b > 0 and a * b - k * a - k * b == N and math.gcd(a, b) == g:
                out.add(abs(a - b))
    return out.pop() if len(out) == 1 else None
