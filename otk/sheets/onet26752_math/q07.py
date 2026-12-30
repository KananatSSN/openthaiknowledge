"""ข้อ 7 — 21³ − 4/3 · 22/7 · 10.5³ = 9261 − 4851 = 4410.

``check`` adds thin layers; w is the 21."""
PARAMS = {'w': 21}
ANSWER = 4410
TOL = 0.01
VARIANTS = [{'w': 42}]


def solve(w=21):
    return w ** 3 * 10 / 21


def check(w=21):
    n, r = 4000, w / 2
    ball = sum(22 / 7 * (r * r - (r - (i + 0.5) * w / n) ** 2) * w / n for i in range(n))
    return w ** 3 - ball

