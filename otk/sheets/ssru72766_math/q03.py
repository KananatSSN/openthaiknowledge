"""ข้อ 3.1 — A = {1 + bn/(n + 1) : n ∈ N} (b = 2): increasing towards 1 + b, so sup A = 3 (not attained).

The answer is sup A. ``check`` takes the 10⁹-th term, rounded (every earlier term is smaller).
"""

PARAMS = {"b": 2}
ANSWER = 3.0
VARIANTS = [{"b": 1}, {"b": 6}, {"b": -2}]
TOL = 1e-6


def solve(b=2):
    return float(1 + b) if b > 0 else 1 + b / 2


def check(b=2):
    terms = [1 + b * n / (n + 1) for n in range(1, 1001)] + [round(1 + b * 10 ** 9 / (10 ** 9 + 1), 6)]
    return max(terms)
