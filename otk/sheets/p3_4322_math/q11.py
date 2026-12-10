"""ข้อ 11 — 7,546, 7,521, 7,496, 7,471 counts down by 25 (option 1).

The answer is the 1-based option that counts down by 25 each time. ``solve`` and ``check`` test the options by different routes; both insist on exactly one."""

PARAMS = {'opts': [[7546, 7521, 7496, 7471], [7251, 7226, 7216, 7201], [9060, 9055, 8950, 8945], [2861, 2811, 2761, 2711]]}
ANSWER = 1
VARIANTS = [{'opts': [[2861, 2811, 2761, 2711], [9060, 9055, 8950, 8945], [7251, 7226, 7216, 7201], [7546, 7521, 7496, 7471]]}, {'opts': [[7546, 7521, 7486, 7471], [7251, 7226, 7201, 7176], [9060, 9055, 8950, 8945], [2861, 2811, 2761, 2711]]}, {'opts': [[7251, 7226, 7216, 7201], [9060, 9055, 8950, 8945], [2861, 2836, 2811, 2786], [7546, 7526, 7506, 7486]]}]


def solve(opts=[[7546, 7521, 7496, 7471], [7251, 7226, 7216, 7201], [9060, 9055, 8950, 8945], [2861, 2811, 2761, 2711]]):
    ok = [i + 1 for i, s in enumerate(opts) if all(s[j + 1] - s[j] == -25 for j in range(len(s) - 1))]
    return ok[0] if len(ok) == 1 else None


def check(opts=[[7546, 7521, 7496, 7471], [7251, 7226, 7216, 7201], [9060, 9055, 8950, 8945], [2861, 2811, 2761, 2711]]):
    ok = []
    for i, s in enumerate(opts):
        if s == [s[0] - 25 * j for j in range(len(s))]:
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None
