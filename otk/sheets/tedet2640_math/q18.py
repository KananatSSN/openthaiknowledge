"""ข้อ 18 — Comics are fewest with 8. The answer is the option number.

``check`` tests the statements one by one; b lists large and small books of novels, comics, tales and lives."""
PARAMS = {'b': ((3, 3), (0, 8), (4, 3), (4, 1))}
ANSWER = 3
VARIANTS = [{'b': ((3, 3), (3, 0), (4, 3), (1, 9))}]


def solve(b=((3, 3), (0, 8), (4, 3), (4, 1))):
    n, c, t, v = (10 * x + y for x, y in b)
    true = (n + c + t + v == 125, t == max(n, c, t, v), v == min(n, c, t, v), n + c == v, n + 10 == t)
    return true.index(False) + 1 if sum(true) == 4 else None


def check(b=((3, 3), (0, 8), (4, 3), (4, 1))):
    size = [sum([10] * x) + y for x, y in b]
    assert sum(size) == 125
    wrong = []
    if sorted(size)[-1] != size[2]:
        wrong.append(2)
    if sorted(size)[0] != size[3]:
        wrong.append(3)
    if size[3] - size[1] != size[0]:
        wrong.append(4)
    if size[2] - size[0] != 10:
        wrong.append(5)
    return wrong[0] if len(wrong) == 1 else None

