"""ข้อ 3 — A = {c/(2n + k) : n ∈ N} (c = 21, k = 5): decreasing in n, so sup A = c/(2 + k) = 3 (attained at n = 1) and inf A = 0 (not attained).

The answer is (sup, inf). ``check`` takes the largest of the first 1000 terms and the 10⁹-th term, rounded.
"""

PARAMS = {"c": 21, "k": 5}
ANSWER = (3.0, 0.0)
VARIANTS = [{"c": 10, "k": 3}, {"c": 1, "k": 0}, {"c": 14, "k": 12}]
TOL = 1e-6


def solve(c=21, k=5):
    return (c / (2 + k), 0.0)


def check(c=21, k=5):
    terms = [c / (2 * n + k) for n in range(1, 1001)]
    return (max(terms), round(c / (2 * 10 ** 9 + k), 6))
