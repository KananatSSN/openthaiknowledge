"""ข้อ 22 — DDD = 3 · 37 · D, so one factor is 37 or 74; 37 · 27 = 999 gives 3 + 7 + 2 + 9 = 21.

``check`` multiplies all pairs; top is the greatest D allowed."""
PARAMS = {'top': 9}
ANSWER = 21
VARIANTS = [{'top': 8}]


def solve(top=9):
    best = 0
    for d in range(1, top + 1):
        for big in (37, 74):
            other, rest = divmod(111 * d, big)
            if rest == 0 and 10 <= other <= 99 and other % 10 == big % 10:
                best = max(best, sum(divmod(big, 10)) + other // 10 + d)
    return best


def check(top=9):
    best = 0
    for a in range(1, 10):
        for c in range(1, 10):
            for b in range(10):
                p = str((10 * a + b) * (10 * c + b))
                if len(p) == 3 and len(set(p)) == 1 and int(p[0]) <= top:
                    best = max(best, a + b + c + int(p[0]))
    return best

