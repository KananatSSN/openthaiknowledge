"""ข้อ 3 — A = 100, 144 has B = 15 factors, C = 2 and D = ค.ร.น.(15, 2) = 30; ห.ร.ม.(100, 15, 30) = 5 = A ÷ 20 (option 1).

The answer is the option equal to the ห.ร.ม. ``check`` counts factors one by one."""

from fractions import Fraction

PARAMS = {'a_div': 10, 'n': 144}
ANSWER = 1
VARIANTS = [{'n': 36}, {'a_div': 20}, {'n': 100}]
NOTE = 'Variants change the numbers; the answer is whichever options equal the ห.ร.ม.'


def solve(a_div=10, n=144):
    import math
    A = a_div * a_div
    m, p, B = n, 2, 1
    while m > 1:
        e = 0
        while m % p == 0:
            m //= p
            e += 1
        B *= e + 1
        p += 1
    C = 2
    D = math.lcm(B, C)
    g = math.gcd(A, B, D)
    opts = [Fraction(A, 20), 2 * B - 10, 3 * C, D - B]
    hit = [i + 1 for i, o in enumerate(opts) if o == g]
    return hit[0] if len(hit) == 1 else tuple(hit)


def check(a_div=10, n=144):
    A = next(a for a in range(1, 10 ** 5) if Fraction(a_div, a) == Fraction(1, a_div))
    B = sum(1 for d in range(1, n + 1) if n % d == 0)
    C = next(p for p in range(2, 100) if all(p % q for q in range(2, p)))
    D = next(m for m in range(1, B * C + 1) if m % B == 0 and m % C == 0)
    g = max(d for d in range(1, min(A, B, D) + 1) if A % d == 0 and B % d == 0 and D % d == 0)
    opts = [A / 20, 2 * B - 10, 3 * C, D - B]
    hit = [i + 1 for i, o in enumerate(opts) if o == g]
    return hit[0] if len(hit) == 1 else tuple(hit)
