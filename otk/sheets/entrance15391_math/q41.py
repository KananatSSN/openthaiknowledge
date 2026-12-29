"""ข้อ 41 — The rule meant is Σy = kΣx²: 15 = 15k (least squares proper gives Σx²y/Σx⁴ = 104/99, near 1 but no option).

``check`` finds the k for which the errors add to zero."""
PARAMS = {'last': 10}
ANSWER = 1
VARIANTS = [{'last': 13}]


def solve(last=10):
    return (1 + 0 + 1 + 3 + last) / 15


def check(last=10):
    D = ((-1, 1), (0, 0), (1, 1), (2, 3), (3, last))
    lo, hi = -100.0, 100.0
    for _ in range(100):
        k = (lo + hi) / 2
        lo, hi = (k, hi) if sum(y - k * x * x for x, y in D) > 0 else (lo, k)
    return lo
