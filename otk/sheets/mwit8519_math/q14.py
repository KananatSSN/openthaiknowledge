"""ข้อ 14 — 1, 2, …, n with one m (1 ≤ m ≤ n) removed has mean M: n(n + 1)/2 − m = M(n − 1). Read as M = 99 5/6 (the transcriber's
reading): n = 199, m = 133, n − m = 66; read as 9 5/6: n = 19, m = 13, n − m = 6. Both are recorded.

The answer is (n − m for 99 5/6, n − m for 9 5/6). ``solve`` uses n ≈ 2M (m between 1 and n forces it) and checks the few n nearby;
``check`` tries every n up to 2000.
"""

from fractions import Fraction

PARAMS = {"means": (Fraction(599, 6), Fraction(59, 6))}
ANSWER = (66, 6)
VARIANTS = [{"means": (Fraction(7, 2), Fraction(15, 2))}, {"means": (Fraction(35, 4), Fraction(57, 2))}, {"means": (Fraction(46, 3), Fraction(49, 3))}]
NOTE = "The mean is handwritten; read as 99 5/6 (first) and as 9 5/6 (second)."


def _hits(M, ns):
    out = []
    for n in ns:
        m = Fraction(n * (n + 1), 2) - M * (n - 1)
        if n > 1 and m.denominator == 1 and 1 <= m <= n:
            out.append(int(n - m))
    return out


def solve(means=(Fraction(599, 6), Fraction(59, 6))):
    res = []
    for M in means:
        c = int(2 * M)
        h = _hits(M, range(max(2, c - 4), c + 5))
        res.append(h[0] if len(h) == 1 else None)
    return tuple(res)


def check(means=(Fraction(599, 6), Fraction(59, 6))):
    res = []
    for M in means:
        h = _hits(M, range(2, 2001))
        res.append(h[0] if len(h) == 1 else None)
    return tuple(res)
