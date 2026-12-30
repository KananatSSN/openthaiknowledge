"""ข้อ 8 — 9 sheets for one rose.

``check`` adds both colours; n is the number of roses."""
PARAMS = {'n': 100}
ANSWER = 900
VARIANTS = [{'n': 80}]


def solve(n=100):
    return (7 + 2) * n


def check(n=100):
    red = green = 0
    for _ in range(n):
        red += 7
        green += 2
    assert 6 * 7 == 42 and 5 * 2 == 10
    return red + green

