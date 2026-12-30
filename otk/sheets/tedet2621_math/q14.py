"""ข้อ 14 — Only 5 is on the first and third card but not on the second.

``check`` adds the values of the cards; a lists the answers yes and no."""
PARAMS = {'a': (True, False, True)}
ANSWER = 5
VARIANTS = [{'a': (True, True, False)}]


def solve(a=(True, False, True)):
    return sum(2 ** k for k, yes in enumerate(a) if yes)


def check(a=(True, False, True)):
    cards = ((1, 3, 5, 7), (2, 3, 6, 7), (4, 5, 6, 7))
    left = [v for v in range(1, 10) if all((v in c) == yes for c, yes in zip(cards, a))]
    return left[0] if len(left) == 1 else None

