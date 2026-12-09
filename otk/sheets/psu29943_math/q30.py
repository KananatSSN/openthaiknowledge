"""ข้อ 30 — 54 consecutive integers with mean 4.5 run from −22 to 31 (a_k = k − 23); m_j averages a at 6j − 4, 6j − 2, 6j, i.e. 6j − 25,
and the m's average 6·5 − 25 = 5.

The answer is the mean of the m's. ``check`` builds the list."""

PARAMS = {'n': 54, 'mean': 4.5}
ANSWER = 5.0
VARIANTS = [{'mean': 0.5}, {'n': 36}, {'n': 18, 'mean': 10.5}]
TOL = 1e-9


def solve(n=54, mean=4.5):
    a1 = mean - (n - 1) / 2
    groups = n // 6
    mid = (1 + groups) / 2
    return a1 + (6 * mid - 2) - 1


def check(n=54, mean=4.5):
    a1 = mean - (n - 1) / 2
    a = [a1 + k for k in range(n)]
    ms = [(a[6 * j + 1] + a[6 * j + 3] + a[6 * j + 5]) / 3 for j in range(n // 6)]
    return sum(ms) / len(ms)
