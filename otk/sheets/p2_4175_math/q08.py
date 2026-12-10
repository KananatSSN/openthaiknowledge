"""ข้อ 8 — 48 pupils in groups of 3, 4 or 6 make 16, 12 or 8 groups; groups of 6 give the fewest (option 3).

Each option is a group size. The answer is the 1-based option giving the fewest groups. ``check`` forms groups one at a time for each option."""

PARAMS = {'n': 48, 'opts': [3, 4, 6]}
ANSWER = 3
VARIANTS = [{'opts': [6, 4, 3]}, {'opts': [3, 8, 6]}, {'n': 24, 'opts': [2, 12, 4]}]


def solve(n=48, opts=[3, 4, 6]):
    g = [n // s for s in opts]
    return g.index(min(g)) + 1 if g.count(min(g)) == 1 else None


def check(n=48, opts=[3, 4, 6]):
    counts = []
    for s in opts:
        left, k = n, 0
        while left >= s:
            left -= s
            k += 1
        counts.append(k)
    for i, c in enumerate(counts):
        if all(c < d for j, d in enumerate(counts) if j != i):
            return i + 1
    return None
