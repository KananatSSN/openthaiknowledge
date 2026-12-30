"""ข้อ 1 — 307, 489, 853.

``check`` uses the closed form 2ⁿ(x − 125) + 125; x is the 216."""
PARAMS = {'x': 216}
ANSWER = 853
VARIANTS = [{'x': 200}]


def solve(x=216):
    x = 2 * x - 125
    while x <= 700:
        x = 2 * x - 125
    return x


def check(x=216):
    return next(v for v in (2 ** n * (x - 125) + 125 for n in range(1, 60)) if v > 700)

