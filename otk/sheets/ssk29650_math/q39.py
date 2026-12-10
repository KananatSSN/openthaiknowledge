"""ข้อ 2.4 — Paris shows 9.30 when Bangkok shows 15.30 and Tokyo 17.30: Tokyo is 8 hours ahead of Paris, so 02.30 in Paris is 10.30.

The answer is Tokyo's time in minutes after midnight (630 = 10.30). The clock readings follow the transcript. ``check`` steps the
clocks forward together."""

PARAMS = {'paris': 570, 'bkk': 930, 'tokyo': 1050, 'now': 150}
ANSWER = 630
VARIANTS = [{'now': 600}, {'tokyo': 1110}, {'paris': 630}]
NOTE = 'Paris is behind and Tokyo ahead of Bangkok, as the stem says.'


def solve(paris=570, bkk=930, tokyo=1050, now=150):
    return (now + tokyo - paris) % 1440


def check(paris=570, bkk=930, tokyo=1050, now=150):
    p, t = paris, tokyo
    while p != now:
        p = (p + 1) % 1440
        t = (t + 1) % 1440
    return t
