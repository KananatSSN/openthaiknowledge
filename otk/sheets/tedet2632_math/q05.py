"""ข้อ 5 — Twice down, three times right and twice up.

``check`` rolls the ball step by step; w is the way with D, R and U."""
PARAMS = {'w': 'DRURURD'}
ANSWER = 98
VARIANTS = [{'w': 'DRURURDR'}]


def solve(w='DRURURD'):
    return 93 - 2 * w.count('D') + w.count('R') + 3 * w.count('U')


def check(w='DRURURD'):
    v = 93
    for ch in w:
        if ch == 'D':
            v -= 2
        elif ch == 'R':
            v += 1
        else:
            v += 3
    return v

