"""ข้อ 20 — 700 in 8,752 and 7 in 2,057.

``check`` makes all numbers; b lists the balls."""
PARAMS = {'b': (0, 5, 2, 7, 8)}
ANSWER = 100
VARIANTS = [{'b': (0, 5, 7, 8, 9)}]


def solve(b=(0, 5, 2, 7, 8)):
    s = sorted(b)
    large = s[:-5:-1]
    small = [s[1], s[0], s[2], s[3]]
    return 10 ** (3 - large.index(7)) // 10 ** (3 - small.index(7))


def check(b=(0, 5, 2, 7, 8)):
    numbers = [v for v in range(1000, 10000) if len(set(str(v))) == 4 and set(str(v)) <= set(map(str, b))]
    place = lambda v: 10 ** str(v)[::-1].index('7')
    return place(max(numbers)) // place(min(numbers))

