"""ข้อ 60 — Σ(x − 9)² is least at the mean, so the mean is 9; 40 = variance + (9 − 7)², variance 36.

``check`` builds data sets with mean 9."""
PARAMS = {'q': 40}
ANSWER = 36
VARIANTS = [{'q': 29}]


def solve(q=40):
    return q - (9 - 7) ** 2


def check(q=40):
    shape = (-3, -1, 0, 4)
    lo, hi = 0.0, 100.0
    for _ in range(100):
        s = (lo + hi) / 2
        lo, hi = (s, hi) if sum((9 + s * d - 7) ** 2 for d in shape) < q * len(shape) else (lo, s)
    return sum((lo * d) ** 2 for d in shape) / len(shape)
