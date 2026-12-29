"""ข้อ 33 — 2¹⁶ subsets of A less the 2¹¹ of {5, …, 15}.

``check`` runs through the subsets as binary numbers."""
PARAMS = {'a': (5, 20), 'b': (1, 15)}
ANSWER = 63488
VARIANTS = [{'b': (1, 12)}, {'a': (8, 20)}]


def solve(a=(5, 20), b=(1, 15)):
    both = max(0, min(a[1], b[1]) - max(a[0], b[0]) + 1)
    return 2 ** (a[1] - a[0] + 1) - 2 ** both


def check(a=(5, 20), b=(1, 15)):
    out = sum(1 << i for i, x in enumerate(range(a[0], a[1] + 1)) if not b[0] <= x <= b[1])
    return sum(m & out != 0 for m in range(1 << (a[1] - a[0] + 1)))
