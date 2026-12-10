"""ข้อ 14 — −2, 1, 4, 7, …: aₙ = 3n − 5, ลู่ออก. The answer is ((0, 3, −5), "diverges") (``_seq``)."""

from ._seq import by_differences, by_fit, verdict

PARAMS = {"terms": (-2.0, 1.0, 4.0, 7.0)}
ANSWER = ((0.0, 3.0, -5.0), "diverges")
VARIANTS = [{"terms": (5.0, 3.0, 1.0, -1.0)}, {"terms": (1.0, 1.0, 1.0, 1.0)}, {"terms": (0.0, 1.0, 3.0, 6.0)}]
TOL = 1e-8


def solve(terms=(-2.0, 1.0, 4.0, 7.0)):
    c = by_differences(terms)
    return (c, verdict(c))


def check(terms=(-2.0, 1.0, 4.0, 7.0)):
    c = by_fit(terms)
    return (c, verdict(c, 1e-6))
