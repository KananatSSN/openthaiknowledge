"""ข้อ 29 — The sum is 1001(I + C) + 110(T + M). For I = 1, T = 0 the smallest number that works is 1074: 1074 + 4701 = 5775 = 35 · 165. The
printed key gives 1254.

``check`` goes through the four-digit numbers; m is the 35."""
PARAMS = {'m': 35}
ANSWER = 1074
VARIANTS = [{'m': 77}]


def solve(m=35):
    return next(1000 * i + 100 * t + 10 * u + c for i in range(1, 10) for t in range(10) for u in range(10) for c in range(1, 10)
                if len({i, t, u, c}) == 4 and (1001 * (i + c) + 110 * (t + u)) % m == 0)


def check(m=35):
    n = 1000
    while True:
        s = str(n)
        if len(set(s)) == 4 and s[3] != '0' and (n + int(s[::-1])) % m == 0:
            return n
        n += 1

