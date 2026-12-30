"""ข้อ 9 — σ(4 · 641) = 7 · 642 = 4494: of the options only the digit 9 appears.

``check`` adds the divisors directly; n is the 2564."""
PARAMS = {'n': 2564}
ANSWER = 9
VARIANTS = [{'n': 2563}]


def solve(n=2564):
    s, p = 1, 2
    while n > 1:
        q = 1
        while n % p == 0:
            n, q = n // p, q * p
        s, p = s * (q * p - 1) // (p - 1), p + 1
    found = [d for d in (9, 8, 7, 6) if str(d) in str(s)]
    return found[0] if len(found) == 1 else tuple(found)


def check(n=2564):
    s = str(sum(d for d in range(1, n + 1) if n % d == 0))
    found = [d for d in (9, 8, 7, 6) if s.count(str(d))]
    return found[0] if len(found) == 1 else tuple(found)

