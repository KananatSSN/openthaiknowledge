"""ข้อ 30 — การทดสอบอัตราส่วนของ Σ (n!)ˢ/kⁿ (s = 1, k = 2): |a_{n+1}/a_n| = (n + 1)ˢ/k → ∞ for s ≥ 1, so the series
diverges (option 1). With s = 0 the ratio is 1/k.

The answer is (ratio limit, verdict) with "inf" for an infinite limit: ("inf", "diverges").
``check`` computes the ratio at n = 10⁴ and 10⁶ in logarithms and reads the trend.
"""

import math

PARAMS = {"s": 1, "k": 2.0}
ANSWER = ("inf", "diverges")
VARIANTS = [{"k": 10.0}, {"s": 0}, {"s": 0, "k": 0.5}]


def _verdict(r):
    if r == "inf" or r > 1:
        return "diverges"
    return "converges" if r < 1 else "inconclusive"


def solve(s=1, k=2.0):
    r = "inf" if s >= 1 else 1 / k
    return (r, _verdict(r))


def check(s=1, k=2.0):
    def log_ratio(n):
        return s * (math.lgamma(n + 2) - math.lgamma(n + 1)) - math.log(k)

    a, b = log_ratio(1e4), log_ratio(1e6)
    r = "inf" if b - a > 1 else round(math.exp(b), 9)
    return (r, _verdict(r))
