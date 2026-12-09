"""ข้อ 23 — ln 2, (ln 3)/4, (ln 4)/9, …: aₙ = ln(n + 1)/n² → 0, so ลู่เข้า (any polynomial denominator of degree ≥ 1 beats the logarithm).

The answer is ((a₆, a₇), "converges", 0). ``solve`` uses the formula; ``check`` fits the listed ln-arguments linearly and
the denominators quadratically (numpy) and evaluates far out.
"""

import math

import numpy as np

PARAMS = {"terms": ((2.0, 1.0), (3.0, 4.0), (4.0, 9.0), (5.0, 16.0), (6.0, 25.0))}
ANSWER = ((math.log(7) / 36, math.log(8) / 49), "converges", 0.0)
VARIANTS = [{"terms": ((3.0, 1.0), (4.0, 4.0), (5.0, 9.0), (6.0, 16.0), (7.0, 25.0))},
            {"terms": ((2.0, 1.0), (4.0, 8.0), (6.0, 27.0), (8.0, 64.0), (10.0, 125.0))},
            {"terms": ((2.0, 2.0), (3.0, 5.0), (4.0, 10.0), (5.0, 17.0), (6.0, 26.0))}]
TOL = 1e-6


def solve(terms=PARAMS["terms"]):
    """aₙ = ln(αn + β)/D(n), with α, β read off the first two terms and D the polynomial through the listed denominators."""
    alpha = terms[1][0] - terms[0][0]
    beta = terms[0][0] - alpha
    dens = [t[1] for t in terms]
    # degree of D: smallest k whose k-th differences are constant
    rows = [dens]
    while len(set(rows[-1])) > 1:
        rows.append([b - a for a, b in zip(rows[-1], rows[-1][1:])])
    degree = len(rows) - 1
    coeffs = np.polyfit(range(1, 6), dens, degree)

    def a(n):
        return math.log(alpha * n + beta) / float(np.polyval(coeffs, n))

    return ((a(6), a(7)), "converges" if degree >= 1 else "diverges", 0.0)


def check(terms=PARAMS["terms"]):
    ns = np.arange(1, 6)
    lin = np.polyfit(ns, [t[0] for t in terms], 1)
    cub = np.polyfit(ns, [t[1] for t in terms], 3)

    def a(n):
        return math.log(np.polyval(lin, n)) / np.polyval(cub, n)

    far = float(a(1e9))
    return ((float(a(6)), float(a(7))), "converges" if abs(far) < 1e-6 else "diverges", round(far, 6) + 0.0)
