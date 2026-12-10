"""ข้อ 1.1 — the 9 is worth 9000, 180 times the 5 (50); primes from 21 to 31 add to 83; ห.ร.ม.(187, 121, 165) = 11; 468 = 2²·3²·13 has
three prime factors: statement 4.

The answer is the true statement. ``check`` recomputes by brute force."""

PARAMS = {'n': 289756, 'lo': 21, 'hi': 31, 'g': (187, 121, 165), 'm': 468}
ANSWER = 4
VARIANTS = [{'m': 210}, {'g': (143, 121, 165)}, {'hi': 59}]


def solve(n=289756, lo=21, hi=31, g=(187, 121, 165), m=468):
    import math
    s = str(n)
    val = lambda d: int(d) * 10 ** (len(s) - 1 - s.index(d))
    isp = lambda p: p > 1 and all(p % q for q in range(2, int(p ** 0.5) + 1))
    sts = [val("9") == 18 * val("5"), sum(p for p in range(lo, hi + 1) if isp(p)) == 165, math.gcd(*g) == 13,
           sum(1 for p in range(2, m + 1) if m % p == 0 and isp(p)) == 3]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)


def check(n=289756, lo=21, hi=31, g=(187, 121, 165), m=468):
    primes = [p for p in range(2, max(m, hi) + 1) if all(p % q for q in range(2, p))]
    place = {d: 10 ** (len(str(n)) - 1 - i) for i, d in enumerate(str(n))}
    gg = max(d for d in range(1, min(g) + 1) if all(x % d == 0 for x in g))
    sts = [9 * place["9"] == 18 * 5 * place["5"], sum(p for p in primes if lo <= p <= hi) == 165, gg == 13, len([p for p in primes if m % p == 0]) == 3]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)
