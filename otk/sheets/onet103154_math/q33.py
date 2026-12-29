"""ข้อ 33 — 2 + 5 = 7 of the 12 young people heard 2 or 3 sermons, so the 6th and 7th values are both 3.

``counts`` holds (times, people). ``check`` writes out the list."""
import statistics

COUNTS = ((2, 2), (3, 5), (4, 3), (5, 1), (6, 1))
PARAMS = {'counts': COUNTS}
ANSWER = 3
VARIANTS = [{'counts': ((2, 2), (3, 4), (4, 4), (5, 1), (6, 1))}, {'counts': ((2, 1), (3, 3), (4, 6), (5, 1), (6, 1))}]


def solve(counts=COUNTS):
    n = sum(f for _, f in counts)

    def at(place):
        run = 0
        for x, f in counts:
            run += f
            if run >= place:
                return x
    return (at((n + 1) // 2) + at(n // 2 + 1)) / 2


def check(counts=COUNTS):
    return statistics.median([x for x, f in counts for _ in range(f)])
