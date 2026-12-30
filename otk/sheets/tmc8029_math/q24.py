"""ข้อ 24 — The three others have at least 234 − F each: 499 − F ≥ 3(234 − F) gives F ≥ 101.5, and 102, 132, 132, 133 works.

``check`` tries the scores; s is the 499."""
PARAMS = {'s': 499}
ANSWER = 102
VARIANTS = [{'s': 505}]


def solve(s=499):
    return max(-((s - 3 * 234) // 2), s - 3 * 155)


def check(s=499):
    for f in range(1, 156):
        for a in range(max(1, 234 - f), 156):
            for b in range(a, 156):
                c = s - f - a - b
                if b <= c <= 155 and a + b >= 234:
                    return f

