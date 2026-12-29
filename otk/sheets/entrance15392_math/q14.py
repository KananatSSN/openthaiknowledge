"""ข้อ 14 — y = (x − 1)²/4 + 1, so AB = 9/4 + 1.

``check`` interpolates through (−3, 5), (1, 1) and (5, 5)."""
PARAMS = {'yc': 5}
ANSWER = 3.25
VARIANTS = [{'yc': 9}]


def solve(yc=5):
    return (yc - 1) / 16 * 9 + 1


def check(yc=5):
    P = ((-3, yc), (1, 1), (5, yc))
    s = 0
    for i, (x, y) in enumerate(P):
        for j, (u, _) in enumerate(P):
            if i != j:
                y *= (4 - u) / (x - u)
        s += y
    return s
