"""ข้อ 4 — The projection of TM on TC is (TM · TC/|TC|²)TC. The answer lists the power of |TC| in the divisor and the direction.

``check`` finds the nearest point of the line and compares; on is the vector projected on."""
from math import sqrt

PARAMS = {'on': 'TC'}
ANSWER = (2, 'TC')
VARIANTS = [{'on': 'TM'}]


def solve(on='TC'):
    return 2, on


def check(on='TC'):
    vectors = {'TM': (1, 2, 5), 'TC': (3, -1, 4)}
    base, other = vectors[on], vectors['TM' if on == 'TC' else 'TC']
    dot = sum(p * q for p, q in zip(base, other))
    size = sqrt(sum(p * p for p in base))
    lo, hi = -50.0, 50.0

    def far(k):
        return sum((q - k * p) ** 2 for p, q in zip(base, other))
    for _ in range(200):
        a, b = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (lo, b) if far(a) < far(b) else (a, hi)
    fits = [e for e in (0, 1, 2, 3) if abs(dot / size ** e - lo) < 1e-6]
    assert len(fits) == 1
    return fits[0], on
