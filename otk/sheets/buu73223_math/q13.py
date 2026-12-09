"""ข้อ 13 — 1·2, 2·3, 3·4, 4·5, …: aₙ = n(n + 1) = n² + n, unbounded, so ลู่ออก.

The answer is ((coefficients of n², n, 1), verdict) = ((1, 1, 0), "diverges"). ``solve`` uses forward differences,
``check`` a numpy fit (``_seq``).
"""

from ._seq import by_differences, by_fit, verdict

PARAMS = {"terms": (2.0, 6.0, 12.0, 20.0)}
ANSWER = ((1.0, 1.0, 0.0), "diverges")
VARIANTS = [{"terms": (3.0, 3.0, 3.0, 3.0)}, {"terms": (1.0, 4.0, 9.0, 16.0)}, {"terms": (0.0, 2.0, 6.0, 12.0)}]
TOL = 1e-8


def solve(terms=(2.0, 6.0, 12.0, 20.0)):
    c = by_differences(terms)
    return (c, verdict(c))


def check(terms=(2.0, 6.0, 12.0, 20.0)):
    c = by_fit(terms)
    return (c, verdict(c, 1e-6))
