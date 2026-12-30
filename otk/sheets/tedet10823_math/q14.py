"""ข้อ 14 — The cone holds 15π.

``check`` fills hour by hour; v is the 3 of 3π."""
PARAMS = {'v': 3}
ANSWER = 5
VARIANTS = [{'v': 2.5}]


def solve(v=3):
    return 9 * 5 / 3 / v


def check(v=3):
    full = sum((3 * (i + 0.5) / 1000) ** 2 * 5 / 1000 for i in range(1000))
    t = 0
    while (t + 1) * v <= full + 0.01:
        t += 1
    return t

