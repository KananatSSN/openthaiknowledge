"""ข้อ 20 — ส้ม + ส้ม = a two-digit number (แอปเปิล, ทุเรียน), each fruit a different digit 1–9; the best is 9 + 9 = 18, giving 8 − 1 = 7.

The answer is the largest ทุเรียน − แอปเปิล over all valid assignments. ``check`` adds each digit to itself and reads the two digits."""

PARAMS = {'digits': [1, 2, 3, 4, 5, 6, 7, 8, 9]}
ANSWER = 7
VARIANTS = [{'digits': [1, 2, 3, 4, 5, 6, 7, 8]}, {'digits': [1, 2, 3, 4, 5, 6, 7]}, {'digits': [1, 2, 3, 4, 6, 7]}]


def solve(digits=[1, 2, 3, 4, 5, 6, 7, 8, 9]):
    best = None
    for s in digits:
        a, d = divmod(2 * s, 10)
        if a in digits and d in digits and len({s, a, d}) == 3:
            best = d - a if best is None else max(best, d - a)
    return best


def check(digits=[1, 2, 3, 4, 5, 6, 7, 8, 9]):
    best = None
    for s in digits:
        t = str(s + s)
        if len(t) == 2:
            a, d = int(t[0]), int(t[1])
            if a in digits and d in digits and a != d and s not in (a, d):
                if best is None or d - a > best:
                    best = d - a
    return best
