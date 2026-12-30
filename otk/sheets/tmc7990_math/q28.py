"""ข้อ 28 — I, T, M, C leave 0, 1, 3, 2 when divided by 4. The sum is at most 4C − 14, so C ≥ 509 and the first
number of the right kind is C = 510, which is reached with I = 500, T = 505, M = 507.

``check`` searches from small C; s is the 2022."""
PARAMS = {'s': 2022}
ANSWER = 510
VARIANTS = [{'s': 2002}]


def solve(s=2022):
    c = (s + 14 + 3) // 4
    while c % 4 != 2:
        c += 1
    return c


def check(s=2022):
    unit = (1, 3, 9, 7)
    c = s // 4
    while True:
        for m in range(c - 1, c - 40, -1):
            for t in range(m - 1, m - 40, -1):
                i = s - c - m - t
                if 0 < i < t and unit[i % 4] < unit[t % 4] < unit[m % 4] < unit[c % 4]:
                    return c
        c += 1
