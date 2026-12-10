"""ข้อ 1.9 — ห.ร.ม. 2CD = 70 gives CD = 35, ค.ร.น. 4CDE = 420 gives E = 3: A = 140, B = 210 and (A + B + E) − CD = 318.

The answer is the expression. ``check`` tries every set of primes."""

PARAMS = {'g': 70, 'lcm_': 420}
ANSWER = 318
VARIANTS = [{'g': 30, 'lcm_': 420}, {'lcm_': 980}, {'g': 42, 'lcm_': 420}]
NOTE = 'Variants keep the gcd and lcm consistent with the given prime shapes.'


def solve(g=70, lcm_=420):
    cd = g // 2
    e = lcm_ // (4 * cd)
    A, B = 4 * cd, 2 * cd * e
    return A + B + e - cd


def check(g=70, lcm_=420):
    import math
    primes = [p for p in range(2, 60) if all(p % q for q in range(2, p))]
    out = set()
    for C in primes:
        for D in primes:
            for E in primes:
                A, B = 4 * C * D, 2 * C * D * E
                if math.gcd(A, B) == g and math.lcm(A, B) == lcm_:
                    out.add(A + B + E - C * D)
    return out.pop() if len(out) == 1 else tuple(sorted(out))
