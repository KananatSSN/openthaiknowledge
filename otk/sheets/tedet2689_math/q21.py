"""ข้อ 21 — 4990–4999, 5000–5009, 5110 and 5111.

``check`` builds the numbers; e is the 5,112."""
PARAMS = {'e': 5112}
ANSWER = 22
VARIANTS = [{'e': 5227}]


def solve(e=5112):
    return sum(n // 100 % 10 == n // 10 % 10 for n in range(4927, e))


def check(e=5112):
    fit = [int(f'{h}{d}{d}{last}') for h in range(4, 6) for d in range(10) for last in range(10)]
    return len([v for v in fit if 4926 < v < e])

