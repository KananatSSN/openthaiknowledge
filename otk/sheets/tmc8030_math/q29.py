"""ข้อ 29 — The three others have pairwise sums of at least 234, together at least 351, so at most 499 − 351 = 148 (with 117 each).

``check`` searches the scores of the others; s is the 499."""
PARAMS = {'s': 499}
ANSWER = 148
VARIANTS = [{'s': 503}]


def solve(s=499):
    return min(155, s - 3 * 234 // 2)


def check(s=499):
    best = 0
    for b in range(1, 156):
        for c in range(max(b, 234 - b), 156):
            for d in (c, c + 1, 155):
                a = s - b - c - d
                if d <= 155 and 1 <= a <= 155 and a + b >= 234 and b + d >= 234:
                    best = max(best, a)
    return best
