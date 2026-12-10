"""ข้อ 26 — GD ∥ BC gives ∠GDH = 180 − 115 = 65°, so n = 180 − 65 − 95 = 20°; ∠BCA = n (corresponding), so m = 160° and m − n = 140°.

The answer is m − n. The figure is read as the transcript describes it. ``check`` sums angles along the straight line."""

PARAMS = {'bhe': 65, 'hdc': 95}
ANSWER = 140
VARIANTS = [{'bhe': 70}, {'hdc': 100}, {'bhe': 55, 'hdc': 85}]
NOTE = 'The figure is read as the transcript describes it.'


def solve(bhe=65, hdc=95):
    n = 180 - hdc - bhe
    m = 180 - n
    return m - n


def check(bhe=65, hdc=95):
    gdh = 180 - (180 - bhe)
    n = 180 - gdh - hdc
    bca = n
    return (180 - bca) - n
