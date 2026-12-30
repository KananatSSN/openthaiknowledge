"""ข้อ 19 — w + d = 13 and 2w + d = 18.

``check`` tries the bases; r is the length of the first rope."""
PARAMS = {'r': 100}
ANSWER = 480
VARIANTS = [{'r': 104}]


def solve(r=100):
    both = (r - 4 * 12) // 4
    other = (r - 16 - 6 * 8) // 2
    w = other - both
    return w * (both - w) * 12


def check(r=100):
    for w in range(1, 60):
        for d in range(w, 60):
            a = 2 * (d + 12) + 2 * (w + 12) + 2 * (w + d)
            b = 2 * (d + 8) + 2 * 2 * (w + 8)
            if a == r and b == r - 16:
                return w * d * 12

