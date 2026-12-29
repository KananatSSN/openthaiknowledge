"""ข้อ 21 — 2, 4, …, 12 lies up to 5 from its mean; every other set lies within about 1.4 of its own.

``rows`` are the five sets. The answer is the option number. ``check`` uses the statistics module."""
import statistics

ROWS = ((500,) * 6, (2, 4, 6, 8, 10, 12), (100, 100, 100, 101, 101, 101), (44, 44, 45, 45, 46, 46),
        (78, 78, 78, 78, 80, 80))
PARAMS = {'rows': ROWS}
ANSWER = 2
VARIANTS = [{'rows': (ROWS[0], *ROWS[2:])}, {'rows': ((1, 2, 3), (5, 5, 9), (4, 4, 4))}, {'rows': (ROWS[3], ROWS[2])}]


def solve(rows=ROWS):
    def spread(r):                               # n·Σx² − (Σx)², divided by n²
        return (len(r) * sum(x * x for x in r) - sum(r) ** 2) / len(r) ** 2
    values = [spread(r) for r in rows]
    return values.index(max(values)) + 1


def check(rows=ROWS):
    return max(range(len(rows)), key=lambda i: statistics.pstdev(rows[i])) + 1
