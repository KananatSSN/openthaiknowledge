"""ข้อ 28 — 21 values without 27 and 7 more with 27.

``check`` shoots all pairs; t is the target with minus for a heart."""
PARAMS = {'t': (0, 1, -1, 3, -3, 9, -9, 27)}
ANSWER = 28
VARIANTS = [{'t': (0, 1, -1, 3, -3, 9, 27)}]


def solve(t=(0, 1, -1, 3, -3, 9, -9, 27)):
    return len({100 + a + b for a in t for b in t})


def check(t=(0, 1, -1, 3, -3, 9, -9, 27)):
    def possible(score):
        return any(score - 100 - a in t for a in t)
    return sum(possible(s) for s in range(50, 200))

