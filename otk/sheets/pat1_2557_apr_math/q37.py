"""ข้อ 37 — subtracting neighbouring equations, aₖ₊₃ = aₖ − 1. 2558 = 2 + 3·852, so a₂₅₅₈ = 2556 − 852 = 1704.

``start`` are the first three terms, whose sum fixes the right side (2576 − k), and ``n`` is the 2558. ``check`` steps
through the printed rule."""
PARAMS = {'start': (12, 2556, 7), 'n': 2558}
ANSWER = 1704
VARIANTS = [{'n': 100}, {'n': 2559}, {'start': (5, -3, 40), 'n': 31}]


def solve(start, n):
    return start[(n - 1) % 3] - (n - 1) // 3


def check(start, n):
    terms = list(start)
    top = sum(start) + 1                                 # 2576
    for k in range(2, n - 1):
        terms.append(top - k - terms[-1] - terms[-2])
    return terms[n - 1]
