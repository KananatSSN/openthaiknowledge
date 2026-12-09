"""ข้อ 22 — −2/3, 3/4, −4/5, 5/6, −6/7, …: aₙ = (−1)ⁿ(n + 1)/(n + 2); |aₙ| → 1 but the sign alternates, so ลู่ออก.

The answer is ((a₆, a₇), verdict) = ((7/8, −8/9), "diverges"). ``check`` fits the numerators and denominators of the
listed terms linearly (numpy), reads the sign pattern, extends to n = 6, 7, and compares far odd and even terms.
"""

import numpy as np

PARAMS = {"terms": ((-2.0, 3.0), (3.0, 4.0), (-4.0, 5.0), (5.0, 6.0), (-6.0, 7.0))}
ANSWER = ((7 / 8, -8 / 9), "diverges")
VARIANTS = [{"terms": ((-1.0, 3.0), (2.0, 5.0), (-3.0, 7.0), (4.0, 9.0), (-5.0, 11.0))},
            {"terms": ((1.0, 2.0), (1.0, 3.0), (1.0, 4.0), (1.0, 5.0), (1.0, 6.0))},
            {"terms": ((-3.0, 4.0), (5.0, 6.0), (-7.0, 8.0), (9.0, 10.0), (-11.0, 12.0))}]
TOL = 1e-9


def solve(terms=PARAMS["terms"]):
    """Reads aₙ = s(n)·(p n + q)/(r n + u) from the first two terms (s alternating if the signs do)."""
    (n1, d1), (n2, d2) = terms[0], terms[1]
    alternating = (n1 < 0) != (n2 < 0)
    p, q = abs(n2) - abs(n1), 2 * abs(n1) - abs(n2)
    r, u = d2 - d1, 2 * d1 - d2
    sign0 = -1 if n1 < 0 else 1

    def a(n):
        s = sign0 * ((-1) ** (n - 1) if alternating else 1)
        return s * (p * n + q) / (r * n + u)

    limit_abs = p / r if r else float("inf")
    verdict = "diverges" if (alternating and limit_abs != 0) or r == 0 and p != 0 else "converges"
    return ((a(6), a(7)), verdict)


def check(terms=PARAMS["terms"]):
    ns = np.arange(1, len(terms) + 1)
    nums = np.array([abs(t[0]) for t in terms])
    dens = np.array([t[1] for t in terms])
    signs = [1 if t[0] >= 0 else -1 for t in terms]
    pn, qn = np.polyfit(ns, nums, 1)
    pd, qd = np.polyfit(ns, dens, 1)

    def a(n):
        s = signs[(n - 1) % 2] if signs[0] != signs[1] else signs[0]
        return s * (pn * n + qn) / (pd * n + qd)

    far_gap = abs(a(10 ** 9) - a(10 ** 9 + 1))
    return ((float(a(6)), float(a(7))), "diverges" if far_gap > 1e-6 else "converges")
