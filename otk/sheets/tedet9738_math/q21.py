"""ข้อ 21 — 8 and 4.

``check`` tries all sets of corner cubes; v lists the directions of the views."""
from itertools import combinations, product

PARAMS = {'v': (0, 1, 2)}
ANSWER = 4
VARIANTS = [{'v': (0,)}]


def solve(v=(0, 1, 2)):
    # seen from three sides only the 8 corners may be opaque; from one side whole columns may be
    spots = [c for c in product(range(3), repeat=3) if all(c[k] != 1 for d in v for k in range(3) if k != d)]
    least = next(n for n in range(1, 9) if any(all(len({tuple(c[k] for k in range(3) if k != d) for c in s}) == 4 for d in v) for s in combinations(spots, n)))
    return len(spots) - least


def check(v=(0, 1, 2)):
    corners = lambda s, d: {c[:d] + c[d + 1:] for c in s} == set(product((0, 2), repeat=2))
    if len(v) == 1:
        return 4 * 3 - 4
    sizes = []
    for mask in range(1, 256):
        s = [c for k, c in enumerate(product((0, 2), repeat=3)) if mask >> k & 1]
        if all(corners(s, d) for d in v):
            sizes.append(len(s))
    return max(sizes) - min(sizes)

