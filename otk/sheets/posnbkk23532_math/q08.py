"""ข้อ 8 — N_k = k(n − k); N_m = N_(m+1) forces n = 2m + 1, and m(m + 1) = 90 gives m = 9, n = 19.

The answer is n for the common value V. ``check`` tries n and k."""

PARAMS = {'V': 90}
ANSWER = 19
VARIANTS = [{'V': 56}, {'V': 132}, {'V': 30}]


def solve(V=90):
    m = 1
    while m * (m + 1) < V:
        m += 1
    assert m * (m + 1) == V
    return 2 * m + 1


def check(V=90):
    for n in range(2, 1000):
        N = [k * (n - k) for k in range(n + 1)]
        if any(N[m] == N[m + 1] == V for m in range(1, n)):
            return n
    return None
