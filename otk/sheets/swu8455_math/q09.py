"""ข้อ 9 — equal spacing round the 18 × 24 board with nails at the corners: the widest is ห.ร.ม. 6 inches, 84/6 = 14 nails.

The answer is the nails. ``check`` places them."""

PARAMS = {'w': 18, 'ln': 24}
ANSWER = 14
VARIANTS = [{'w': 20}, {'ln': 30}, {'w': 12, 'ln': 42}]


def solve(w=18, ln=24):
    import math
    return 2 * (w + ln) // math.gcd(w, ln)


def check(w=18, ln=24):
    g = max(d for d in range(1, min(w, ln) + 1) if w % d == 0 and ln % d == 0)
    pts = {(x, 0) for x in range(0, ln + 1, g)} | {(x, w) for x in range(0, ln + 1, g)} | {(0, y) for y in range(0, w + 1, g)} | {(ln, y) for y in range(0, w + 1, g)}
    return len(pts)
