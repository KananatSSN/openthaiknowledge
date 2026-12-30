"""ข้อ 1 — 36, 42, 32, 35 and 27. The answer is the option number.

``check`` adds again and again; o lists the number of parts and one part."""
PARAMS = {'o': ((4, 9), (7, 6), (8, 4), (7, 5), (9, 3))}
ANSWER = 2
VARIANTS = [{'o': ((4, 9), (7, 5), (8, 4), (7, 6), (9, 3))}]


def solve(o=((4, 9), (7, 6), (8, 4), (7, 5), (9, 3))):
    return max(range(5), key=lambda k: o[k][0] * o[k][1]) + 1


def check(o=((4, 9), (7, 6), (8, 4), (7, 5), (9, 3))):
    sums = [sum([b] * a) for a, b in o]
    return sums.index(sorted(sums)[-1]) + 1

