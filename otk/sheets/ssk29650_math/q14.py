"""ข้อ 1.14 — 05.19 + 40 min = 05.59, + 2 h 16 min = 08.15: the clock with the minute hand on 3 just past 8 (option 4).

The answer is the arrival time in minutes after midnight (495 = 08.15). ``check`` adds minute by minute."""

PARAMS = {'stop': 319, 'eat': 40, 'drive': 136}
ANSWER = 495
VARIANTS = [{'eat': 50}, {'drive': 120}, {'stop': 300}]
NOTE = 'The four clocks show 7.45, 8.45, 9.30 and 8.15; 495 minutes is 08.15, clock ง.'


def solve(stop=319, eat=40, drive=136):
    return stop + eat + drive


def check(stop=319, eat=40, drive=136):
    t = stop
    for _ in range(eat + drive):
        t += 1
    return t % 1440
