"""ข้อ 27 — 10 see all three, 40 only the first, and 75 the third: 0.375, not 0.45.

``check`` tries the number who see all three and fills in the seven regions."""
PARAMS = {'none': 30}
ANSWER = '4'
VARIANTS = [{'none': 25}, {'none': 35}]


def solve(none=30):
    both = 200 - none - 65 - 45 - 35            # the second and third only
    all3 = 35 - both
    first = 65 - (90 - 45 - 35) - 15
    truth = (all3 == 10, 200 - none == 170, first == 40, 35 + 15 + both == 90)
    return ', '.join(str(i) for i, t in enumerate(truth, 1) if not t)


def check(none=30):
    for n in range(16):
        r13, r23 = 15 - n, 35 - n
        r12 = 90 - 45 - r23 - n
        r1 = 65 - r12 - r13 - n
        if min(r12, r1) >= 0 and none + r1 + 45 + 35 + r12 + r13 + r23 + n == 200:
            p = (n / 200, (200 - none) / 200, r1 / 200, (35 + r13 + r23 + n) / 200)
            return ', '.join(str(i) for i, (v, s) in enumerate(zip(p, (0.05, 0.85, 0.2, 0.45)), 1) if abs(v - s) > 1e-9)
