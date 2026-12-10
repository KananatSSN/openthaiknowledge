"""ข้อ 11 — a regular n-gon has n(n − 3)/2 diagonals, n/2 of them through the centre when n is even: n = 8 gives 16, so the angles
add to 1080°.

The answer is the angle sum. ``check`` builds the polygon and tests each diagonal for the centre."""

PARAMS = {'k': 16}
ANSWER = 1080
VARIANTS = [{'k': 30}, {'k': 48}, {'k': 14}]


def solve(k=16):
    n = 4
    while n * (n - 3) // 2 - (n // 2 if n % 2 == 0 else 0) < k:
        n += 1
    assert n * (n - 3) // 2 - (n // 2 if n % 2 == 0 else 0) == k
    return (n - 2) * 180


def check(k=16):
    import math
    for n in range(4, 100):
        P = [(math.cos(2 * math.pi * i / n), math.sin(2 * math.pi * i / n)) for i in range(n)]
        cnt = 0
        for i in range(n):
            for j in range(i + 2, n):
                if i == 0 and j == n - 1:
                    continue
                mx, my = (P[i][0] + P[j][0]) / 2, (P[i][1] + P[j][1]) / 2
                cnt += not (abs(mx) < 1e-9 and abs(my) < 1e-9)
        if cnt == k:
            return (n - 2) * 180
    return None
