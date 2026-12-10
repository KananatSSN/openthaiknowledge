"""ข้อ 17 — (3,795 ÷ 15) × 90 = 22,770 baht (option 1). The answer is the value of that number sentence. ``check`` boxes and sells one box at a time."""

PARAMS = {'eggs': 3795, 'box': 15, 'p': 90}
ANSWER = 22770
VARIANTS = [{'eggs': 3900}, {'p': 120}, {'eggs': 1440, 'box': 12, 'p': 75}]


def solve(eggs=3795, box=15, p=90):
    q, r = divmod(eggs, box)
    return q * p if r == 0 else None


def check(eggs=3795, box=15, p=90):
    t, left = 0, eggs
    while left >= box:
        left -= box
        t += p
    return t if left == 0 else None
