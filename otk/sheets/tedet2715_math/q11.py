"""ข้อ 11 — Tom is 12, Amy 14, David 9 and Bobby 8.

``check`` gives the ages to the children in every way; a lists the ages."""
from itertools import permutations

PARAMS = {'a': (16, 14, 12, 9, 8)}
ANSWER = 16
VARIANTS = [{'a': (15, 14, 12, 9, 8)}]


def solve(a=(16, 14, 12, 9, 8)):
    for tom in a:
        if tom + 2 in a and tom - 3 in a:
            rest = set(a) - {tom, tom + 2, tom - 3}
            if min(rest) < tom - 3:
                return max(rest)


def check(a=(16, 14, 12, 9, 8)):
    found = {lucas for tom, lucas, amy, david, bobby in permutations(a) if amy == tom + 2 and david == tom - 3 and bobby < david}
    return found.pop() if len(found) == 1 else None

