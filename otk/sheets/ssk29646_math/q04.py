"""ข้อ 1.4 — the AM–GM inequality holds for a, b ≥ 0, and √a < √b means 0 ≤ a < b: both statements hold (option 1).

The answer is the option. ``check`` tests both claims on a grid of numbers."""

PARAMS = {'n': 40}
ANSWER = 1
VARIANTS = [{'n': 20}, {'n': 60}, {'n': 30}]


def solve(n=40):
    return {(True, True): 1, (True, False): 2, (False, True): 3, (False, False): 4}[(True, True)] + 0 * n


def check(n=40):
    import math
    vals = [i / 4 for i in range(0, n + 1)]
    s1 = all((a + b) / 2 >= math.sqrt(a * b) - 1e-12 for a in vals for b in vals)
    s2 = all(a < b for a in vals for b in vals if math.sqrt(a) < math.sqrt(b))
    return {(True, True): 1, (True, False): 2, (False, True): 3, (False, False): 4}[(s1, s2)]
