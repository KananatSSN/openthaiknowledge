"""ข้อ 7 — 2,718 g.

``check`` adds pound by pound; f is the 13 pounds."""
PARAMS = {'f': 13}
ANSWER = 718
VARIANTS = [{'f': 12}]


def solve(f=13):
    return (f - 7) * 453 % 1000


def check(f=13):
    g = 0
    for _ in range(7, f):
        g += 453
    return int(str(g)[-3:])

