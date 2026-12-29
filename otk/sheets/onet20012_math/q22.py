"""ข้อ 22 — With 11 values Q₁ and Q₃ are the 3rd and 9th: the ranges are 4, 5, 5, 7 and 7, so option 1 is smallest.

``rows`` are the values of the five dot plots. ``check`` uses the statistics module."""
import statistics

ROWS = ((1, 2, 3, 4, 5, 5, 6, 7, 7, 9, 10), (1, 2, 4, 5, 5, 6, 6, 7, 9, 9, 10), (1, 2, 3, 4, 5, 6, 6, 7, 8, 9, 10),
        (1, 1, 2, 4, 5, 6, 6, 8, 9, 9, 10), (1, 1, 2, 2, 3, 6, 8, 9, 9, 10, 10))
PARAMS = {'rows': ROWS}
ANSWER = 1
VARIANTS = [{'rows': (ROWS[3], ROWS[1], ROWS[4])}, {'rows': (ROWS[4], ROWS[3], ROWS[2])[1:]},
            {'rows': (ROWS[2], ROWS[4], ROWS[0])}]


def solve(rows=ROWS):
    spans = [r[8] - r[2] for r in rows]
    assert spans.count(min(spans)) == 1
    return spans.index(min(spans)) + 1


def check(rows=ROWS):
    def iqr(r):
        q = statistics.quantiles(r, n=4)
        return q[2] - q[0]
    return min(range(len(rows)), key=lambda i: iqr(rows[i])) + 1
