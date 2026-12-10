"""ข้อ 6 — 4,290 turns of the second hand are 4,290 minutes = 71 h 30 min; from 8.30 that is 8 o'clock.

The answer is the hour shown (12-hour dial). ``check`` advances minute by minute."""

PARAMS = {'start': (8, 30), 'turns': 4290}
ANSWER = 8
VARIANTS = [{'turns': 4320}, {'start': (9, 0)}, {'turns': 90}]
NOTE = 'The answer is the hour on the dial; the exact time is 8.00.'


def solve(start=(8, 30), turns=4290):
    m = (start[0] * 60 + start[1] + turns) % 720
    return m // 60 if m // 60 else 12


def check(start=(8, 30), turns=4290):
    h, m = start
    for _ in range(turns):
        m += 1
        if m == 60:
            m = 0
            h = h % 12 + 1
    return h
