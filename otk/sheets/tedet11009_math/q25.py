"""ข้อ 25 — The sum is 5 times the middle number; 18 is a Sunday at the edge. The answer is the option number.

``check`` moves the figure over the calendar; f is the column of the first day (Sunday is 0)."""
PARAMS = {'f': 4}
ANSWER = 3
VARIANTS = [{'f': 1}]


def solve(f=4):
    bad = [k for k, s in enumerate((60, 75, 90, 105, 115), 1) if (s // 5 - 1 + f) % 7 in (0, 6)]
    return bad[0] if len(bad) == 1 else None


def check(f=4):
    day = {divmod(f + d - 1, 7): d for d in range(1, 31)}
    sums = set()
    for r in range(6):
        for c in range(1, 6):
            five = [day.get(x) for x in ((r, c), (r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1))]
            if all(five):
                sums.add(sum(five))
    bad = [k for k, s in enumerate((60, 75, 90, 105, 115), 1) if s not in sums]
    return bad[0] if len(bad) == 1 else None

