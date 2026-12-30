"""ข้อ 7 — The dot goes on by 1, the diamond by 2, the star by 4 and the ring by a half turn. The answer is the option number.

``check`` tries all steps; o lists the places of dot, diamond, star and number 1 in the options."""
PARAMS = {'o': [(0, 4, 7, 1), (6, 3, 1, 5), (0, 3, 5, 5), (2, 3, 7, 1), (2, 4, 1, 1)]}
ANSWER = 1
VARIANTS = [{'o': [(6, 3, 1, 5), (0, 3, 5, 5), (2, 3, 7, 1), (2, 4, 1, 1), (0, 4, 7, 1)]}]


def solve(o=[(0, 4, 7, 1), (6, 3, 1, 5), (0, 3, 5, 5), (2, 3, 7, 1), (2, 4, 1, 1)]):
    first, second, fourth = (6, 0, 7, 1), (7, 2, 3, 5), (1, 6, 3, 5)
    third = tuple((2 * b - a) % 8 for a, b in zip(first, second))
    assert tuple((3 * b - 2 * a) % 8 for a, b in zip(first, second)) == fourth
    return o.index(third) + 1


def check(o=[(0, 4, 7, 1), (6, 3, 1, 5), (0, 3, 5, 5), (2, 3, 7, 1), (2, 4, 1, 1)]):
    good = []
    for k, t in enumerate(o, 1):
        rows = zip((6, 0, 7, 1), (7, 2, 3, 5), t, (1, 6, 3, 5))
        if all(any((a + s) % 8 == b and (b + s) % 8 == c and (c + s) % 8 == d for s in range(8)) for a, b, c, d in rows):
            good.append(k)
    return good[0] if len(good) == 1 else None

