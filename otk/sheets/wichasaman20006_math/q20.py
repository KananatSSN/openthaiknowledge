"""ข้อ 20 — x + y = 18. P₂₀ sits at position 0.2·80 = 16, in 41–50: 40.5 + 10(16 − 6)/x = 50.5 gives x = 10, y = 8.
The top 10% start at P₉₀, position 72, in 81–90 (69 below): 80.5 + 10(72 − 69)/8 = 84.25.

Classes start at 31 with width 10; ``counts`` uses None for x and y. ``check`` tries every integer x with a general
grouped-percentile routine."""
from fractions import Fraction

PARAMS = {'counts': (6, None, 18, 25, 10, None, 3), 'n': 80, 'p': 20, 'val': Fraction(101, 2), 'top': 10}
ANSWER = Fraction(337, 4)
VARIANTS = [{'p': 25}, {'top': 20}, {'p': 25, 'top': 5}]


def solve(counts=(6, None, 18, 25, 10, None, 3), n=80, p=20, val=Fraction(101, 2), top=10):
    known = sum(c for c in counts if c is not None)
    pos = Fraction(p * n, 100)
    # val lies in class 2 (41–50): 40.5 + 10(pos − counts[0])/x = val
    if not 40.5 < val <= 50.5:
        return None
    x = 10 * (pos - counts[0]) / (val - Fraction(81, 2))
    if x.denominator != 1 or not 0 < x <= n - known:
        return None
    full = list(counts)
    full[1], full[5] = int(x), n - known - int(x)
    pos = Fraction((100 - top) * n, 100)
    cum = 0
    for i, f in enumerate(full):
        if cum + f >= pos and f > 0:
            return Fraction(61, 2) + 10 * i + 10 * (pos - cum) / f
        cum += f
    return None


def percentile(full, q):
    pos = Fraction(q * sum(full), 100)
    cum = 0
    for i, f in enumerate(full):
        lower = Fraction(61, 2) + 10 * i
        if f and cum < pos <= cum + f:
            return lower + 10 * (pos - cum) / f
        cum += f
    return None


def check(counts=(6, None, 18, 25, 10, None, 3), n=80, p=20, val=Fraction(101, 2), top=10):
    known = sum(c for c in counts if c is not None)
    hits = []
    for x in range(0, n - known + 1):
        full = list(counts)
        full[1], full[5] = x, n - known - x
        if percentile(full, p) == val:
            hits.append(percentile(full, 100 - top))
    return hits[0] if len(hits) == 1 else None
