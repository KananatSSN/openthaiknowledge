"""ข้อ 23 — every PAT number has five different digits, odd and even in turn from an odd one, with the sum 17; each of the other numbers breaks
one of these. Only 72341 fits.

``choices`` are the four numbers. The answer lists the PAT numbers among them. ``check`` tests the rule on the printed examples and
builds all PAT numbers."""
from itertools import permutations

PARAMS = {'choices': (75401, 13562, 72341, 83051)}
ANSWER = (3,)
VARIANTS = [{'choices': (16325, 12345, 98765, 10583)}, {'choices': (36125, 36521, 56123, 14723)}, {'choices': (17, 854, 90341, 34325)}]


def solve(choices):
    def fits(n):
        d = [int(c) for c in str(n)]
        return len(d) == len(set(d)) == 5 and sum(d) == 17 and all(v % 2 != i % 2 for i, v in enumerate(d))
    return tuple(i for i, n in enumerate(choices, 1) if fits(n))


def check(choices):
    made = set()
    for a, c, e in permutations((1, 3, 5, 7, 9), 3):
        for b, d in permutations((0, 2, 4, 6, 8), 2):
            if a + b + c + d + e == 17:
                made.add(10000 * a + 1000 * b + 100 * c + 10 * d + e)
    assert {16325, 34721, 12347, 52163, 90341, 50381} <= made
    assert not made & {2564, 12345, 854, 12635, 34325, 45026}
    return tuple(i for i, n in enumerate(choices, 1) if n in made)
