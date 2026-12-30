"""ข้อ 16 — Together 34 kg, so the heaviest is 34 − 21.

``check`` tries the masses; w lists the pairs."""
PARAMS = {'w': (21, 22, 25)}
ANSWER = 13
VARIANTS = [{'w': (21, 22, 27)}]


def solve(w=(21, 22, 25)):
    return sum(w) // 2 - min(w)


def check(w=(21, 22, 25)):
    a, b, c = sorted(w)
    return next(x for x in range(1, 50) for y in range(1, x) for z in range(1, y) if (y + z, x + z, x + y) == (a, b, c))

