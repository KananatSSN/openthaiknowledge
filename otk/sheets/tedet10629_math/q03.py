"""ข้อ 3 — 8, 9, 6, 4, 3. The answer is the option number.

``check`` tries all orders; o lists the options."""
from itertools import permutations

PARAMS = {'o': [68943, 69843, 89432, 89643, 98643]}
ANSWER = 4
VARIANTS = [{'o': [69843, 89432, 89643, 98643, 68943]}]


def solve(o=[68943, 69843, 89432, 89643, 98643]):
    rest = sorted((3, 8, 2, 4, 6), reverse=True)
    return o.index(int(''.join(map(str, [rest[0], 9, *rest[1:4]])))) + 1


def check(o=[68943, 69843, 89432, 89643, 98643]):
    best = max(int(''.join(t)) for t in permutations('389246', 5) if t[1] == '9')
    return next(k for k, x in enumerate(o, 1) if x == best)

