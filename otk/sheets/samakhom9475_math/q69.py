"""ข้อ 69 — 100 − 50 − 20 − 11 + 10 + 5 + 2 − 1 = 35.

``check`` tests each number; N is the last number."""
PARAMS = {'N': 100}
ANSWER = 35
VARIANTS = [{'N': 200}]


def solve(N=100):
    return N - N // 2 - N // 5 - N // 9 + N // 10 + N // 18 + N // 45 - N // 90


def check(N=100):
    return sum(n % 2 != 0 and n % 5 != 0 and n % 9 != 0 for n in range(1, N + 1))
