"""ข้อ 23 — The mode of A is 28, so c = 3; the median 30 gives 3a + 2b = 28.

``check`` tests all the digits; m is the factor 3 of a."""
from statistics import median, mode

PARAMS = {'m': 3}
ANSWER = 25
VARIANTS = [{'m': 1}]


def solve(m=3):
    c = 2 * (28 - 25)  - 3
    a, b = next((a, b) for a in range(9, c, -1) for b in range(a - 1, c, -1) if 260 + 3 * a + 2 * b + 4 * c == 300)
    return m * a + 2 * b - c


def check(m=3):
    A = (10, 16, 22, 22, 28, 28, 28, 30, 32, 35, 35, 38, 42, 44, 49)
    out = set()
    for a in range(10):
        for b in range(a):
            for c in range(b):
                B = [10 + a, 20, 20 + c, 20 + c, 20 + c, 30 + c, 30 + b, 30 + a, 40 + b, 40 + a]
                if median(B) == mode(A) and sum(B) == 10 * median(A):
                    out.add(m * a + 2 * b - c)
    return out.pop() if len(out) == 1 else None

