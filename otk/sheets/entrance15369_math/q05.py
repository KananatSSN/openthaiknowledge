"""ข้อ 5 — the line goes through the means, so a = 30 and y = 75.

``check`` steps from the mean along the slope."""
PARAMS = {'x': 60, 'm': 0.75}
ANSWER = 75
VARIANTS = [{'x': 80}, {'m': 0.5}]


def solve(x=60, m=0.75):
    a = 60 - m * 40
    return a + m * x


def check(x=60, m=0.75):
    return 60 + (x - 40) * m
