"""ข้อ 3 — A = {a + b/n² : n ∈ N} ((a, b) = (6, 7)): decreasing, so sup A = a + b = 13 (n = 1) and inf A = a = 6 (not attained).

The answer is (sup, inf). ``solve`` handles either sign of b; ``check`` takes the extremes of the first 1000 terms and the 10⁶-th
term, rounded.
"""

PARAMS = {"a": 6, "b": 7}
ANSWER = (13.0, 6.0)
VARIANTS = [{"a": 0, "b": 1}, {"a": -2, "b": 5}, {"a": 4, "b": -3}]
TOL = 1e-6


def solve(a=6, b=7):
    return (float(a + b), float(a)) if b > 0 else (float(a), float(a + b))


def check(a=6, b=7):
    terms = [a + b / n ** 2 for n in range(1, 1001)]
    far = round(a + b / 10 ** 12, 6)
    return (max(terms + [far]), min(terms + [far]))
