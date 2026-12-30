"""ข้อ 18 — 110 · 60 − 70 · 60 ÷ 2 − 40 · 40 ÷ 2 = 3700 m².

``check`` goes round the corners; f is FE."""
PARAMS = {'f': 20}
ANSWER = 37
VARIANTS = [{'f': 40}]


def solve(f=20):
    h = f + 40
    return (110 * h - 70 * h // 2 - 40 * 40 // 2) // 100


def check(f=20):
    p = [(0, f + 40), (70, 0), (110, 40), (110, f + 40)]
    return abs(sum(p[i - 1][0] * p[i][1] - p[i][0] * p[i - 1][1] for i in range(4))) // 200

