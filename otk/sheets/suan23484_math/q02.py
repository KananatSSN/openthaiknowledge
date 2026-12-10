"""ข้อ 2 — S = 35m and K = 35n with mn = 15 coprime: S = 105 = 3 × 5 × 7 (three primes) and K = 175, so 2S + K = 385.

The answer is 2S + K. ``check`` tries every pair."""

PARAMS = {'g': 35, 'lm': 525, 'primes': 3}
ANSWER = 385
VARIANTS = [{'lm': 1155}, {'g': 21, 'lm': 315}, {'primes': 2}]


def solve(g=35, lm=525, primes=3):
    import math
    out = set()
    q = lm // g
    for m in range(1, q + 1):
        if q % m == 0 and math.gcd(m, q // m) == 1 and m < q // m:
            Sv, Kv = g * m, g * q // m
            npr = sum(1 for p in range(2, Sv + 1) if Sv % p == 0 and all(p % k for k in range(2, p)))
            if npr == primes:
                out.add(2 * Sv + Kv)
    return out.pop() if len(out) == 1 else (tuple(sorted(out)) if out else None)


def check(g=35, lm=525, primes=3):
    import math
    out = set()
    for Sv in range(1, lm + 1):
        for Kv in range(Sv + 1, lm + 1):
            if math.gcd(Sv, Kv) == g and Sv * Kv // g == lm:
                ps = [p for p in range(2, Sv + 1) if Sv % p == 0 and all(p % k for k in range(2, int(p ** 0.5) + 1))]
                if len(ps) == primes:
                    out.add(2 * Sv + Kv)
    return out.pop() if len(out) == 1 else (tuple(sorted(out)) if out else None)
