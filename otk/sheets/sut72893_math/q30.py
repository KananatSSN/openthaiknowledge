"""ข้อ 30 — การทดสอบอัตราส่วนของ Σ kⁿ/nˢ (k = 3, s = 3): |a_{n+1}/a_n| = k(n/(n + 1))ˢ → k = 3 > 1, diverges (option 1).

The answer is (r, verdict). ``check`` evaluates the ratio at n = 10⁷.
"""

PARAMS = {"k": 3.0, "s": 3}
ANSWER = (3.0, "diverges")
VARIANTS = [{"k": 0.5}, {"s": 1}, {"k": 1.0, "s": 2}]
TOL = 1e-6


def _verdict(r):
    if abs(r - 1) < 1e-6:
        return "inconclusive"
    return "diverges" if r > 1 else "converges"


def solve(k=3.0, s=3):
    return (k, _verdict(k))


def check(k=3.0, s=3):
    n = 1e7
    r = k * (n / (n + 1)) ** s
    return (r, _verdict(r))
