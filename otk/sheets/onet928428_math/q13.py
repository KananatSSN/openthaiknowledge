"""ข้อ 13 — DC = AC = 10.2, so BC = 10.2 − 4.2 = 6, and x = ∠ACB = 90° − 36° = 54°. The answer is the pair (x, BC).

``check`` adds up the triangle and the segment; a is the 36."""
PARAMS = {'a': 36}
ANSWER = (54, 6.0)
VARIANTS = [{'a': 40}]


def solve(a=36):
    return (90 - a, round(10.2 - 4.2, 9))


def check(a=36):
    x = next(v for v in range(1, 180) if v + a + 90 == 180)
    bc = next(v / 10 for v in range(1, 103) if v + 42 == 102)
    return (x, bc)

