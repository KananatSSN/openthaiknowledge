"""ข้อ 30 — 24 pupils up to Thursday: 4, 8, 3 and 9; on Friday 3, 9, 9 and 6.

``check`` tries the total; k is how many fewer play football than dance."""
PARAMS = {'k': 2}
ANSWER = 15
VARIANTS = [{'k': 3}]


def solve(k=2):
    found = set()
    for t in range(24, 42, 24):                    # fewer than 7 readers up to Thursday
        read, dance, ball = t // 6, t // 3, 3 * t // 8
        art = t - read - dance - ball
        for more in range(100):
            total = 4 * art + 7 + dance + more + dance + more - k
            if total == 3 * (dance + more) and 7 - read < min(more, 3 * art, dance + more - k - ball):
                found.add(dance + more - k)
    return found.pop() if len(found) == 1 else None


def check(k=2):
    found = set()
    for dance in range(1, 60):
        ball, total = dance - k, 3 * dance
        art = total - dance - ball - 7
        if art > 0 and art % 4 == 0:
            old = art // 4 * 8                       # art was 1/8 up to Thursday
            if old % 24 == 0 and old // 6 <= 7 and dance > old // 3 and ball > old * 3 // 8:
                if 7 - old // 6 < min(dance - old // 3, ball - old * 3 // 8, art * 3 // 4):
                    found.add(ball)
    return found.pop() if len(found) == 1 else None
