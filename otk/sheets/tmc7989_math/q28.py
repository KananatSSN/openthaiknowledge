"""ข้อ 28 — I, T, M, C leave 0, 3, 1, 2 when divided by 4. The sum is at most 4C − 10, so C = 510; then T = 507, M = 509 and I = 496 work.

``check`` searches from small C; s is the 2022."""
PARAMS = {'s': 2022}
ANSWER = 507
VARIANTS = [{'s': 2002}]


def solve(s=2022):
    c = (s + 10 + 3) // 4
    while c % 4 != 2:
        c += 1
    t = c - 3
    while True:                                             # M is c − 1, c − 5, …; I takes the rest
        if any(0 < s - c - m - t < t and (s - c - m - t) % 4 == 0 for m in range(c - 1, t, -4)):
            return t
        t -= 4


def check(s=2022):
    unit = (1, 7, 9, 3)
    c = s // 4
    while True:
        best = 0
        for m in range(c - 1, c - 40, -1):
            for t in range(m - 1, m - 40, -1):
                i = s - c - m - t
                if 0 < i < t and unit[i % 4] < unit[t % 4] < unit[m % 4] < unit[c % 4]:
                    best = max(best, t)
        if best:
            return best
        c += 1

