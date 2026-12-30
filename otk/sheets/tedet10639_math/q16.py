"""ข้อ 16 — B = (−1, −4). The answer is the option number.

``check`` walks along the four sides; h is the length 6."""
PARAMS = {'h': 6}
ANSWER = 3
VARIANTS = [{'h': 7}]


def solve(h=6):
    return {-7: 1, -6: 2, -5: 3, -4: 4, -3: 5}[-1 + 2 - h]


def check(h=6):
    low = 2 - h
    edge = [(x, y) for x in range(-1, 5) for y in range(low, 3) if x in (-1, 4) or y in (low, 2)]
    return (-7, -6, -5, -4, -3).index(min(x + y for x, y in edge)) + 1

