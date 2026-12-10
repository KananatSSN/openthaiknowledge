"""ข้อ 21 — x = 12; ห.ร.ม.(12, y) = 6 with ค.ร.น. = 2y in (160, 200] gives y = 90. Then y ÷ x = 7.5 exactly, so statement 1 is false;
7x = 84 ≤ 90, xy = 1080 has 32 factors and y has three prime factors.

The answer is the false statement. ``check`` searches y."""

from fractions import Fraction

PARAMS = {'g': 6, 'lo': 160, 'hi': 200}
ANSWER = 1
VARIANTS = [{'hi': 220}, {'lo': 170}, {'lo': 120, 'hi': 160}]
NOTE = 'Variants change the ค.ร.น. window; the answer is whichever statements fail for every y that fits.'


def solve(g=6, lo=160, hi=200):
    import math
    x = int(1 / ((Fraction(2, 3) + Fraction(3, 8)) / (5 - Fraction(5, 6))) / Fraction(1, 3))
    ys = [y for y in range(1, 10 ** 4) if math.gcd(x, y) == g and lo < math.lcm(x, y) <= hi]
    out = set()
    for y in ys:
        n, p, cnt = x * y, 2, 1
        while n > 1:
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            cnt *= e + 1
            p += 1
        primes = sum(1 for q in range(2, y + 1) if y % q == 0 and all(q % k for k in range(2, q)))
        sts = [Fraction(y, x) > Fraction(15, 2), 7 * x <= y, cnt == 32, primes == 3]
        out.add(tuple(sts))
    if len(out) != 1:
        return None
    sts = list(out.pop())
    bad = [i + 1 for i, s in enumerate(sts) if not s]
    return bad[0] if len(bad) == 1 else (tuple(bad) if bad else 0)


def check(g=6, lo=160, hi=200):
    x = 12
    def gcd(a, b):
        while b:
            a, b = b, a % b
        return a
    ys = [y for y in range(1, 1000) if gcd(x, y) == g and lo < x * y // gcd(x, y) <= hi]
    res = set()
    for y in ys:
        divs = sum(1 for d in range(1, x * y + 1) if x * y % d == 0)
        primes = [q for q in range(2, y + 1) if y % q == 0 and all(q % k for k in range(2, q))]
        res.add((y / x > 7.5, 7 * x <= y, divs == 32, len(primes) == 3))
    if len(res) != 1:
        return None
    sts = list(res.pop())
    bad = [i + 1 for i, s in enumerate(sts) if not s]
    return bad[0] if len(bad) == 1 else (tuple(bad) if bad else 0)
