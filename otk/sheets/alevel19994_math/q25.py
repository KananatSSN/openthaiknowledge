"""ข้อ 25 — Q₁ is the 2nd height and Q₃ the 6th: 175 − 150 = 25 cm.

Quartiles stand at r(n + 1)/4. ``check`` uses the statistics module."""
import statistics

PARAMS = {'heights': (142, 150, 153, 160, 166, 175, 180)}
ANSWER = 25
VARIANTS = [{'heights': (142, 148, 153, 160, 166, 175, 180)}, {'heights': (140, 150, 151, 160, 166, 171, 180)},
            {'heights': (135, 141, 150, 155, 160, 169, 171)}]


def solve(heights=(142, 150, 153, 160, 166, 175, 180)):
    s = sorted(heights)
    assert len(s) == 7
    return s[5] - s[1]


def check(heights=(142, 150, 153, 160, 166, 175, 180)):
    q = statistics.quantiles(heights, n=4)
    return q[2] - q[0]
