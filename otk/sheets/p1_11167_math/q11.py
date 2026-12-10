"""ข้อ 11 — the frames labelled 1, 4 and 8 each hold 2 smiley faces; 1 + 4 + 8 = 13.

Each frame is (label, smiley count). The answer is the sum of the labels of the frames that share the same smiley count (exactly one such group). ``check`` groups frames by count."""

PARAMS = {'frames': [(1, 2), (2, 1), (4, 2), (8, 2), (16, 0)]}
ANSWER = 13
VARIANTS = [{'frames': [(1, 2), (2, 1), (4, 3), (8, 3), (16, 0)]}, {'frames': [(1, 0), (2, 1), (4, 2), (8, 1), (16, 1)]}, {'frames': [(1, 1), (2, 1), (4, 2), (8, 3), (16, 4)]}]


def solve(frames=[(1, 2), (2, 1), (4, 2), (8, 2), (16, 0)]):
    from collections import Counter
    c = Counter(k for _, k in frames)
    groups = [k for k, v in c.items() if v > 1]
    return sum(lab for lab, k in frames if k == groups[0]) if len(groups) == 1 else None


def check(frames=[(1, 2), (2, 1), (4, 2), (8, 2), (16, 0)]):
    groups = {}
    for lab, k in frames:
        groups.setdefault(k, []).append(lab)
    shared = [g for g in groups.values() if len(g) > 1]
    return sum(shared[0]) if len(shared) == 1 else None
