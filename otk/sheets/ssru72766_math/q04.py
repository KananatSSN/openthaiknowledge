"""ข้อ 3.2 — A = {1 + bn/(n + 1) : n ∈ N} (b = 2): increasing, so inf A = 1 + b/2 = 2 (attained at n = 1).

The answer is inf A. ``check`` takes the least of the first 1000 terms and the 10⁹-th, rounded.
"""

PARAMS = {"b": 2}
ANSWER = 2.0
VARIANTS = [{"b": 1}, {"b": 6}, {"b": -2}]
TOL = 1e-6


def solve(b=2):
    return 1 + b / 2 if b > 0 else float(1 + b)


def check(b=2):
    terms = [1 + b * n / (n + 1) for n in range(1, 1001)] + [round(1 + b * 10 ** 9 / (10 ** 9 + 1), 6)]
    return min(terms)
