"""ข้อ 12 — The 10th of the 19 heights is 162, not 164; the other four values are right.

Places are k(n + 1)/100: 10, 5 and 15. ``claims`` are the five numbers claimed. The answer lists the wrong claims.
``check`` uses the statistics module."""
import statistics

WEIGHTS = (49, 50, 52, 60, 61, 62, 63, 65, 65, 69, 70, 71, 73, 74, 75, 76, 76, 78, 80)
HEIGHTS = (150, 151, 152, 153, 154, 154, 158, 161, 161, 162, 164, 165, 167, 168, 170, 171, 173, 174, 176)
PARAMS = {'claims': (31, 69, 14, 164, 170)}
ANSWER = '4'
VARIANTS = [{'claims': (31, 70, 14, 162, 170)}, {'claims': (30, 69, 14, 162, 171)}, {'claims': (31, 69, 14, 162, 170)}]


def solve(claims=(31, 69, 14, 164, 170)):
    true = (WEIGHTS[-1] - WEIGHTS[0], WEIGHTS[9], WEIGHTS[14] - WEIGHTS[4], HEIGHTS[9], HEIGHTS[14])
    return ', '.join(str(i) for i, (c, t) in enumerate(zip(claims, true), 1) if c != t) or 'ไม่มี'


def check(claims=(31, 69, 14, 164, 170)):
    w, h = statistics.quantiles(WEIGHTS, n=4), statistics.quantiles(HEIGHTS, n=4)
    true = (max(WEIGHTS) - min(WEIGHTS), statistics.median(WEIGHTS), w[2] - w[0], h[1], h[2])
    return ', '.join(str(i) for i in range(1, 6) if claims[i - 1] != true[i - 1]) or 'ไม่มี'
