"""ข้อ 125 — m − n and m + n are both even: (2, 36), (4, 18), (6, 12).

``check`` searches all pairs; N is the difference of the squares."""
PARAMS = {'N': 72}
ANSWER = ((9, 3), (11, 7), (19, 17))
VARIANTS = [{'N': 48}]


def solve(N=72):
    return tuple(sorted(((d + N // d) // 2, (N // d - d) // 2) for d in range(1, N)
                        if N % d == 0 and d * d < N and (d + N // d) % 2 == 0))


def check(N=72):
    return tuple((m, n) for m in range(1, N + 1) for n in range(1, m) if m * m - n * n == N)
