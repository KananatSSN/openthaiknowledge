"""ข้อ 30 — 9 books in the box, two of every kind on the table, and one more.

``check`` lets chance play as badly as possible; k is the number of kinds."""
PARAMS = {'k': 5}
ANSWER = 20
VARIANTS = [{'k': 4}]


def solve(k=5):
    return 3 * (12 // 3 - 1) + 2 * k + 1


def check(k=5):
    worst = {(0, (0,) * k)}
    taken = 0
    while worst:                              # all situations in which the box is not full yet
        taken += 1
        after = set()
        for box, table in worst:
            for i in range(k):
                new = list(table)
                new[i] += 1
                full = box + 3 if new[i] == 3 else box
                new[i] %= 3
                if full < 12:
                    after.add((full, tuple(sorted(new))))
        worst = after
    return taken
