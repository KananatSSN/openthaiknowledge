"""ข้อ 16 — 63, 25, 49 and 56.

``check`` finds the readers by trying; t is the 193."""
PARAMS = {'t': 193}
ANSWER = 38
VARIANTS = [{'t': 188}]


def solve(t=193):
    seen = (63, 49, 56)
    n = seen + (t - sum(seen),)
    return max(n) - min(n)


def check(t=193):
    reading = next(v for v in range(t) if 10 * (6 + 4 + 5) + (3 + 9 + 6) + v == t)
    n = sorted([63, 49, 56, reading])
    return n[-1] - n[0]

