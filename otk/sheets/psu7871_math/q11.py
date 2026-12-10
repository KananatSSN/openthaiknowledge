"""ข้อ 11 — everyone passes something: 64 + 68 + 71 − 47 − 48 − |C ∩ B| + |P ∩ C ∩ B| = 100, so |C ∩ B| − |P ∩ C ∩ B| = 8.

The answer is the count passing chemistry and biology but not physics. ``check`` tries every consistent Venn diagram."""

PARAMS = {'n': 100, 'single': (64, 68, 71), 'pc': 47, 'pb': 48}
ANSWER = 8
VARIANTS = [{'pc': 45}, {'single': (64, 70, 71)}, {'n': 98}]


def solve(n=100, single=(64, 68, 71), pc=47, pb=48):
    return sum(single) - pc - pb - n


def check(n=100, single=(64, 68, 71), pc=47, pb=48):
    P, C, B = single
    out = set()
    for cb in range(0, n + 1):
        for t in range(0, min(pc, pb, cb) + 1):
            regions = [P - pc - pb + t, C - pc - cb + t, B - pb - cb + t, pc - t, pb - t, cb - t, t]
            if min(regions) >= 0 and sum(regions) == n:
                out.add(cb - t)
    return out.pop() if len(out) == 1 else None
