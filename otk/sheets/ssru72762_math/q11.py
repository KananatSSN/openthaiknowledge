"""ข้อ 9 — Σ ((a + (−1)ᵏ)/k^q)ᵏ (q = 1): by the root test |term|^(1/k) = |a ± 1|/k^q → 0 < 1, so it converges (absolutely) for every a; for
q = 0 the root is |a ± 1|, one of which is ≥ 1, and the terms do not tend to 0.

The answer is the verdict for the given a (a = 0). ``solve`` decides by q; ``check`` applies the root test numerically at k = 10⁴ and 10⁴ + 1.
"""

PARAMS = {"a": 0.0, "q": 1.0}
ANSWER = "converges"
VARIANTS = [{"a": 10.0}, {"a": -3.0, "q": 0.5}, {"a": 0.5, "q": 0.0}]
NOTE = "The answer holds for every a; recorded for a = 0 (the variants change a)."


def solve(a=0.0, q=1.0):
    return "converges" if q > 0 else "diverges"


def check(a=0.0, q=1.0):
    k = 10 ** 4
    roots = [abs(a + (-1) ** j) / j ** q for j in (k, k + 1)]
    return "converges" if max(roots) < 1 else "diverges"
