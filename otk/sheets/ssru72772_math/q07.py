"""ข้อ 7 — a Cauchy sequence is bounded: with ε = 1, |xₙ| ≤ |x_N| + 1 for n ≥ N, so |xₙ| ≤ max(|x₁|, …, |x_N|, |x_N| + 1).

A proof item; the answer records sup |xₙ| for the Cauchy sequence xₙ = c·Σₖ≤ₙ (−1)ᵏ⁺¹/k (c = 1): its first term |c|, since the partial
sums stay between c/2 and c. ``check`` takes the maximum over n ≤ 10⁵.
"""

PARAMS = {"c": 1.0}
ANSWER = 1.0
VARIANTS = [{"c": 2.5}, {"c": -3.0}, {"c": 0.1}]
TOL = 1e-12
NOTE = "A proof; recorded as a bound of one Cauchy sequence (its supremum)."


def solve(c=1.0):
    return abs(c)


def check(c=1.0):
    s, best = 0.0, 0.0
    for k in range(1, 10 ** 5 + 1):
        s += c * (-1) ** (k + 1) / k
        best = max(best, abs(s))
    return best
