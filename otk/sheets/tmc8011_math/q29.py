"""ข้อ 29 — f is 41 between 25 and 66, 41 + 2k to the right (k ≤ 1957) and to the left (k ≤ 2048): 2049 values.

``check`` collects the values; N is 2023."""
PARAMS = {'N': 2023}
ANSWER = 2049
VARIANTS = [{'N': 100}]


def solve(N=2023):
    return max(N - 66, N + 25) + 1


def check(N=2023):
    return len({abs(x - 25) + abs(x - 66) for x in range(-N, N + 1)})
