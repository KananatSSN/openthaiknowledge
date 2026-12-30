"""ข้อ 5 — 220 kg need two full apples.

``check`` tries the numbers; t is the 970."""
PARAMS = {'t': 970}
ANSWER = 2
VARIANTS = [{'t': 1080}]


def solve(t=970):
    return (t - 350 - 210 - 190) // 100


def check(t=970):
    d = next(v for v in range(1000) if 350 + 210 + 190 + v == t)
    return max(n for n in range(10) if 100 * n <= d)

