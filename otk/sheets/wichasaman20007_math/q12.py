"""ข้อ 12 — prime by prime: gcd(a, 2520) = 60 fixes 2², 3¹, at least 5¹ and no 7; lcm(a, 420) = 4620 = 2²·3·5·7·11
allows at most 5¹ and needs 11¹. So a = 2²·3·5·11 = 660, which lies in [650, 800).

The answer recorded is a itself (choice 4 is the interval holding it). ``check`` tries every a up to the lcm."""
import math

PARAMS = {'g': 60, 'A': 2520, 'L': 4620, 'B': 420}
ANSWER = 660
VARIANTS = [{'g': 42, 'A': 252, 'L': 84, 'B': 12}, {'g': 110, 'A': 440, 'L': 220, 'B': 20},
            {'g': 20, 'A': 140, 'L': 140, 'B': 70}]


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


def solve(g=60, A=2520, L=4620, B=420):
    fg, fA, fL, fB = factor(g), factor(A), factor(L), factor(B)
    primes = set(fg) | set(fA) | set(fL) | set(fB)
    if any(p not in fL and p in fg for p in primes):
        return None
    a = 1
    for p in primes:
        # min(e, A_p) = g_p and max(e, B_p) = L_p
        ok = [e for e in range(0, fL.get(p, 0) + 1)
              if min(e, fA.get(p, 0)) == fg.get(p, 0) and max(e, fB.get(p, 0)) == fL.get(p, 0)]
        if len(ok) != 1:
            return None
        a *= p ** ok[0]
    return a


def check(g=60, A=2520, L=4620, B=420):
    hits = [a for a in range(1, L + 1) if math.gcd(a, A) == g and a * B // math.gcd(a, B) == L]
    return hits[0] if len(hits) == 1 else None
