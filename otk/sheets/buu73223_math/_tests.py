"""Convergence verdicts for Σ aₙ, by the named test and numerically.

Numerically: a term that does not tend to 0 means divergence (nth-term test); a ratio a_{n+1}/aₙ settling above 1 means
divergence (ratio test); nᵖaₙ settling to a positive limit with p > 1 means convergence (limit comparison with Σ 1/nᵖ).
"""

def numeric(term, p=None):
    big = [term(n) for n in (10 ** 3, 10 ** 5)]
    ratio = term(61) / term(60)
    if p is not None:
        lim = [n ** p * term(n) for n in (10 ** 5, 10 ** 7)]
        if abs(lim[1] - lim[0]) < 1e-3 * abs(lim[1]) and p > 1:
            return (True, "limit comparison")
    if abs(big[1]) > abs(big[0]) > 1:
        return (False, "nth-term")
    if ratio > 1 + 1e-6:
        return (False, "ratio")
    return (None, "inconclusive")

