"""ข้อ 22 — a + b = 16. The median 17.5 lies in 16 – 20 (boundaries 15.5 – 20.5): 17.5 = 15.5 + 5(20 − (10 + a))/b, so 2b = 50 − 5a and
a = 6, b = 10. The mean is (3·4 + 8·6 + 13·6 + 18·10 + 23·10 + 28·4)/40 = 16.5.

The answer is the mean. ``solve`` solves the two linear conditions; ``check`` tries every split of a + b."""

from fractions import Fraction

PARAMS = {'counts': (4, None, 6, None, 10, 4), 'n': 40, 'median': Fraction(35, 2)}
ANSWER = Fraction(33, 2)
VARIANTS = [{'median': 18}, {'n': 44, 'median': Fraction(37, 2)}, {'median': Fraction(37, 2)}]

MIDS = (3, 8, 13, 18, 23, 28)


def solve(counts=PARAMS['counts'], n=40, median=Fraction(35, 2)):
    s = n - sum(c for c in counts if c is not None)            # a + b
    # median in class 4 (index 3): median = 15.5 + 5(n/2 − (c0 + a + c2))/b with b = s − a
    L, c0, c2 = Fraction(31, 2), counts[0], counts[2]
    # (median − L)(s − a) = 5(n/2 − c0 − c2 − a)
    k = median - L
    a = (5 * (Fraction(n, 2) - c0 - c2) - k * s) / (5 - k)
    b = s - a
    full = [counts[0], a, counts[2], b, counts[4], counts[5]]
    return sum(f * m for f, m in zip(full, MIDS)) / n


def check(counts=PARAMS['counts'], n=40, median=Fraction(35, 2)):
    s = n - sum(c for c in counts if c is not None)
    hits = []
    for a in range(0, s + 1):
        full = [counts[0], a, counts[2], s - a, counts[4], counts[5]]
        cum = 0
        for i, f in enumerate(full):
            if cum + f >= Fraction(n, 2) and f:
                med = Fraction(5 * i + 1) - Fraction(1, 2) + 5 * (Fraction(n, 2) - cum) / f
                break
            cum += f
        if med == median:
            hits.append(sum(f * m for f, m in zip(full, MIDS)) / Fraction(n))
    return hits[0] if len(hits) == 1 else None
