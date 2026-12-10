"""ข้อ 13 — มิกุ's tray holds 5 pieces; trays 1, 2 and 4 hold 5 and tray 3 holds 6 (option 3).

Each tray is a 3 × 3 grid of 0/1. The answer is the 1-based option whose count differs from the reference tray. ``check`` counts cell by cell."""

PARAMS = {'ref': [[1, 1, 1], [0, 1, 0], [0, 1, 0]], 'opts': [[[1, 0, 0], [1, 0, 0], [1, 1, 1]], [[0, 0, 1], [0, 1, 1], [1, 1, 0]], [[1, 0, 0], [1, 1, 0], [1, 1, 1]], [[1, 1, 0], [0, 1, 1], [0, 1, 0]]]}
ANSWER = 3
VARIANTS = [{'ref': [[1, 0, 1], [1, 1, 0], [0, 1, 0]]}, {'opts': [[[1, 0, 0], [1, 0, 0], [1, 1, 0]], [[0, 0, 1], [0, 1, 1], [1, 1, 0]], [[1, 0, 0], [1, 0, 0], [1, 1, 1]], [[1, 1, 0], [0, 1, 1], [0, 1, 0]]]}, {'opts': [[[1, 0, 0], [1, 0, 0], [1, 1, 1]], [[0, 0, 1], [0, 1, 1], [1, 1, 1]], [[1, 0, 0], [1, 1, 0], [0, 1, 1]], [[1, 1, 0], [0, 1, 1], [0, 1, 0]]]}]


def solve(ref=[[1, 1, 1], [0, 1, 0], [0, 1, 0]], opts=[[[1, 0, 0], [1, 0, 0], [1, 1, 1]], [[0, 0, 1], [0, 1, 1], [1, 1, 0]], [[1, 0, 0], [1, 1, 0], [1, 1, 1]], [[1, 1, 0], [0, 1, 1], [0, 1, 0]]]):
    want = sum(map(sum, ref))
    ok = [i + 1 for i, t in enumerate(opts) if sum(map(sum, t)) != want]
    return ok[0] if len(ok) == 1 else None


def check(ref=[[1, 1, 1], [0, 1, 0], [0, 1, 0]], opts=[[[1, 0, 0], [1, 0, 0], [1, 1, 1]], [[0, 0, 1], [0, 1, 1], [1, 1, 0]], [[1, 0, 0], [1, 1, 0], [1, 1, 1]], [[1, 1, 0], [0, 1, 1], [0, 1, 0]]]):
    def count(t):
        k = 0
        for row in t:
            for c in row:
                k += c
        return k
    ok = [i + 1 for i, t in enumerate(opts) if count(t) != count(ref)]
    return ok[0] if len(ok) == 1 else None
