"""ข้อ 28 — Σ(−1)^{n−1}/nᵖ สำหรับ p = 1/2, 1/3, 1, 3/2: all converge (alternating series test); absolutely
iff p > 1 (p-series). So three converge conditionally and one absolutely (option 2).

The answer is (conditional count, absolute count) = (3, 1). ``check`` tests Σ1/nᵖ by its tail S(2N) − S(N),
which tends to 0 only for p > 1 (it is about (2^{1−p} − 1)N^{1−p}/(1 − p), at least ln 2 for p ≤ 1).
"""

PARAMS = {"ps": (0.5, 1 / 3, 1.0, 1.5)}
ANSWER = (3, 1)
VARIANTS = [{"ps": (2.0, 3.0, 0.5, 1.5)}, {"ps": (1.0, 0.25)}, {"ps": (1.1, 4.0, 2.5)}]


def solve(ps=(0.5, 1 / 3, 1.0, 1.5)):
    absolute = sum(1 for p in ps if p > 1)
    return (len(ps) - absolute, absolute)


def check(ps=(0.5, 1 / 3, 1.0, 1.5)):
    n = 200000
    absolute = 0
    for p in ps:
        tail = sum(k ** -p for k in range(n + 1, 2 * n + 1))
        absolute += tail < 0.3
    return (len(ps) - absolute, absolute)
