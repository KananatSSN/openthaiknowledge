"""ข้อ 5 — A has twice B, so the five bags left add to a multiple of 3: of 163, only removing 22 works (141 = 94 + 47, e.g. 21 + 26 for B).

The answer is the broken bag. ``check`` tries every split."""

PARAMS = {'bags': (21, 22, 26, 27, 32, 35)}
ANSWER = 22
VARIANTS = [{'bags': (20, 22, 26, 27, 32, 35)}, {'bags': (21, 22, 26, 27, 32, 36)}, {'bags': (11, 13, 17, 19, 23, 29)}]
NOTE = 'Variants change a bag; the answer is every broken bag that leaves a valid split.'


def solve(bags=(21, 22, 26, 27, 32, 35)):
    from itertools import combinations
    out = set()
    for broken in bags:
        rest = list(bags)
        rest.remove(broken)
        if sum(rest) % 3:
            continue
        if any(sum(c) * 3 == sum(rest) for c in combinations(rest, 2)):
            out.add(broken)
    return out.pop() if len(out) == 1 else tuple(sorted(out))


def check(bags=(21, 22, 26, 27, 32, 35)):
    from itertools import permutations
    out = set()
    for p in permutations(range(6)):
        a, b, broken = p[:3], p[3:5], p[5]
        if sum(bags[i] for i in a) == 2 * sum(bags[i] for i in b):
            out.add(bags[broken])
    return out.pop() if len(out) == 1 else tuple(sorted(out))
