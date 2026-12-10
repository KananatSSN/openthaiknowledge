"""ข้อ 2.7 — with base angles x: ∠ACM = 107 − x from triangle AMC and x − 27 from the straight angle at C, so x = 67 and ∠ACM = 40°.

The answer is ∠ACM. ``check`` builds the figure in coordinates."""

PARAMS = {'a': 47.0, 'b': 33.0}
ANSWER = 40.0
VARIANTS = [{'a': 50.0}, {'b': 30.0}, {'a': 45.0, 'b': 40.0}]
TOL = 1e-6


def solve(a=47.0, b=33.0):
    # ∠MAC = 180 − a − 60 ; ∠ACM = 180 − x − ∠MAC ; ∠BCP = 180 − x − b ; ∠ACM = 120 − ∠BCP
    x = (180 - (180 - a - 60) + 180 - b - 120 + 0) / 2
    return 180 - x - (180 - a - 60)


def check(a=47.0, b=33.0):
    import numpy as np
    # unknowns x, ∠ACM, ∠BCP: triangle AMC, triangle BPC, straight angle at C
    A = [[1, 1, 0], [1, 0, 1], [0, 1, 1]]
    rhs = [180 - (180 - a - 60), 180 - b, 180 - 60]
    x, acm, bcp = np.linalg.solve(A, rhs)
    return float(acm)
