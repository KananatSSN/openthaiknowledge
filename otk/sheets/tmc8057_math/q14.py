"""ข้อ 14 — Only ∀y∃x and ∃x∃y are true for whole numbers.

``check`` tests a finite part of the whole numbers, large enough for the squares; universe can be {0, 1}."""
PARAMS = {'two': False}
ANSWER = 2
VARIANTS = [{'two': True}]


def solve(two=False):
    # in {0, 1} every number is its own square: ∀x∃y holds as well
    return 3 if two else 2


def check(two=False):
    small = range(2) if two else range(-9, 10)
    big = range(2) if two else range(-100, 101)
    return sum((all(any(y * y == x for x in big) for y in small), any(all(y * y == x for x in small) for y in big),
                all(any(y * y == x for y in big) for x in small), any(all(y * y == x for y in small) for x in big),
                any(y * y == x for x in small for y in small)))
