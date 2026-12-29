"""ข้อ 35 — the counts are 2, 4, 6, 28, 30, 6, 4; Q₁ is the 20th score, in 60–69 (the counts reach 12, then 40), so choice 3 is true.

Read from the histogram. The others: 50–79 has 64, which is 60 more than the 4 who got 90 or more; 4 of 80 is 5%; Q₃,
the 60th score, is in 70–79. The answer lists the true choices. ``check`` lays the 80 scores out in order."""
from fractions import Fraction

HEIGHTS = (25, 50, 75, 350, 375, 75, 50)        # thousandths, for 30–39, 40–49, …, 90–99
PARAMS = {'heights': HEIGHTS, 'n': 80}
ANSWER = '3'
VARIANTS = [{'heights': (25, 50, 75, 175, 375, 200, 100)}]


def solve(heights=HEIGHTS, n=80):
    def group(share):
        run = 0
        for i, h in enumerate(heights):
            run += h
            if run >= share:
                return 30 + 10 * i
    truth = [Fraction(n * (sum(heights[2:5]) - heights[6]), 1000) == 50, heights[6] == 100, group(250) == 60, group(750) == 80]
    return ', '.join(str(i) for i, t in enumerate(truth, 1) if t) or 'ไม่มี'


def check(heights=HEIGHTS, n=80):
    scores = [30 + 10 * i for i, h in enumerate(heights) for _ in range(h * n // 1000)]
    assert len(scores) == n
    top = scores.count(90)
    truth = [sum(50 <= s < 80 for s in scores) - top == 50, top * 100 == 10 * n,
             scores[n // 4 - 1] == 60, scores[3 * n // 4 - 1] == 80]
    return ', '.join(str(i) for i, t in enumerate(truth, 1) if t) or 'ไม่มี'
