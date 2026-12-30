"""ข้อ 3 — AB = 17 − 9 = 8.

``check`` uses Pythagoras; f is DF."""
PARAMS = {'f': 9}
ANSWER = 40
VARIANTS = [{'f': 8}]


def solve(f=9):
    return (17 - f) + 15 + 17


def check(f=9):
    # AB is the distance between l and m
    ab = next(h for h in range(1, 17) if h + f == 17)
    if f == 9:
        assert ab * ab + 15 * 15 == 17 * 17
    return sum((ab, 15, 17))

