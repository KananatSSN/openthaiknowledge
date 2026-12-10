"""ข้อ 6 — the discriminants are 256 − 20a (original, and the leading/constant swap), 25 + 64a (leading/middle) and a² + 320
(middle/constant); for 1 ≤ a ≤ 12 all three are squares only at a = 11.

The answer is the tuple of a for Ax² + Bx + a. ``solve`` tests discriminants; ``check`` looks for rational roots by the rational
root theorem."""

PARAMS = {'A': 5, 'B': -16}
ANSWER = (11,)
VARIANTS = [{'A': 3, 'B': -10}, {'A': 7, 'B': -16}, {'A': 2, 'B': -9}]
NOTE = 'Variants were chosen so that exactly the listed a survive; the check searches a up to 399.'


def solve(A=5, B=-16):
    import math
    sq = lambda v: v >= 0 and math.isqrt(v) ** 2 == v
    out = []
    for a in range(1, B * B // (4 * A) + 1):
        if sq(B * B - 4 * A * a) and sq(A * A - 4 * B * a) and sq(a * a - 4 * A * B):
            out.append(a)
    return tuple(out)


def check(A=5, B=-16):
    from fractions import Fraction as Fr
    def divs(v):
        v = abs(v)
        return [k for k in range(1, v + 1) if v % k == 0]
    def rational(p, q, r):
        for u in divs(r):
            for w in divs(p):
                for sg in (1, -1):
                    x = Fr(sg * u, w)
                    if p * x * x + q * x + r == 0:
                        return True
        return False
    out = []
    for a in range(1, 400):
        if all(rational(*c) for c in ((A, B, a), (B, A, a), (a, B, A), (A, a, B))):
            out.append(a)
    return tuple(out)
