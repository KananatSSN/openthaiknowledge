"""ข้อ 15 — After 1 + 2 + 3 + 4 + 5 = 15 terms the sixth group starts, so term 19 is 4.

``check`` writes the terms; n is the 19."""
PARAMS = {'n': 19}
ANSWER = 4
VARIANTS = [{'n': 24}]


def solve(n=19):
    k = 0
    while n > k + 1:
        k += 1
        n -= k
    return n


def check(n=19):
    a = [j for k in range(1, n + 1) for j in range(1, k + 1)]
    return a[n - 1]

