"""ข้อ 8 — with t = |x|, (t − 1)(t − 4)(t + 3) ≤ 0 for 1 ≤ t ≤ 4, so a = 4 and b = −4: 396.

``c`` holds the 2, 11 and 12. ``check`` comes in from far on both sides."""
PARAMS = {'c': (2, 11, 12)}
ANSWER = 396
VARIANTS = [{'c': (4, 7, 10)}, {'c': (4, -1, 6)}, {'c': (6, 1, 6)}]


def solve(c):
    p, q, r = c
    t = max(t for t in range(1, abs(r) + 1) if t ** 3 - p * t * t - q * t + r == 0)
    return 100 * t - t


def check(c):
    p, q, r = c
    inside = lambda x: abs(x) ** 3 - p * x * x - q * abs(x) + r <= 0
    ends = []
    for sign in (1, -1):
        k = 50000
        while not inside(sign * (k / 1000 + 0.00037)):
            k -= 1
        a, b = k / 1000 + 0.00037, (k + 1) / 1000 + 0.00037
        for _ in range(60):
            m = (a + b) / 2
            a, b = (m, b) if inside(sign * m) else (a, m)
        ends.append(sign * a)
    return 100 * ends[0] + ends[1]
