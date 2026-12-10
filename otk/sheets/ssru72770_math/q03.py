"""ข้อ 3 — A = {n²/(n² + b) : n ∈ N} (b = 1): increasing towards 1, so sup A = 1 (not attained) and inf A = 1/(1 + b) = 1/2 (n = 1).

The answer is (sup, inf). ``check`` takes the least of the first 1000 terms and the rounded 10⁹-th term.
"""

PARAMS = {"b": 1}
ANSWER = (1.0, 0.5)
VARIANTS = [{"b": 3}, {"b": 9}, {"b": 0.5}]
TOL = 1e-6
NOTE = "N is taken as {1, 2, 3, …}, as the transcriber did (with 0 in N the infimum would be 0)."


def solve(b=1):
    return (1.0, 1 / (1 + b))


def check(b=1):
    terms = [n * n / (n * n + b) for n in range(1, 1001)]
    return (round(10 ** 18 / (10 ** 18 + b), 6), min(terms))
