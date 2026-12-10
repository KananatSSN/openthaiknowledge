"""ข้อ 19 — the steps are 60, 30 and 20 cm high, each 40 wide and 50 deep: 110 × 40 × 50 = 220000 cm³.

The answer is the volume. The heights are read from the figure as the transcript describes it (step 1 is 40 above step 3). ``check``
adds the blocks."""

PARAMS = {'h3': 20, 'over': 40, 'h2': 30, 'w': 40, 'd': 50}
ANSWER = 220000
VARIANTS = [{'over': 50}, {'h2': 35}, {'d': 60}]
NOTE = "Step 1's height is read as 20 + 40 = 60: the 40 bracket runs from step 1's top down to step 3's top."


def solve(h3=20, over=40, h2=30, w=40, d=50):
    return (h3 + over + h2 + h3) * w * d


def check(h3=20, over=40, h2=30, w=40, d=50):
    return sum(h * w * d for h in (h3 + over, h2, h3))
