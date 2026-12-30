"""ข้อ 43 — With x hours of history, y of English, 2x of maths and 30 − 3x − y of chemistry the total is 250 + 6x + 3y, largest at (6, 6).

``check`` searches quarter hours; the answer is (history, English, maths, chemistry) and c is the least time for chemistry."""
PARAMS = {'c': 6}
ANSWER = (6, 6, 12, 6)
VARIANTS = [{'c': 3}]


def solve(c=6):
    # corner of x + y = 12 and 3x + y = 30 − c
    x = (18 - c) / 2
    return x, 12 - x, 2 * x, c


def check(c=6):
    best = None
    for i in range(0, 61):
        for j in range(0, 121):
            h, e = i / 4, j / 4
            m = 2 * h
            k = 30 - h - e - m
            if h + e >= 3 and m + k >= 18 and k >= c:
                score = 40 + 7 * h + 40 + 6 * e + 30 + 4 * m + 50 + 3 * k
                if best is None or score > best[0]:
                    best = (score, (h, e, m, k))
    return best[1]
