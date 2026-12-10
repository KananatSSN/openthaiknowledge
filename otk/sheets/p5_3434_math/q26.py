"""ข้อ 26 — each 3-minute cycle gains 5 − 1 = 4 cm; after 9 cycles (27 minutes) the snail is at 36 cm and climbs the last 5 cm in 2 more minutes: 29 minutes (option 2).

The snail climbs up cm in t minutes at a steady pace, then rests a minute and slips down cm. The answer is the least time to reach the rim. ``check`` simulates in hundredths of a minute."""

from fractions import Fraction

PARAMS = {'h': 41, 'up': 5, 't': 2, 'down': 1}
ANSWER = 29
VARIANTS = [{'h': 50}, {'down': 2}, {'h': 30, 'up': 6, 't': 3, 'down': 2}]


def solve(h=41, up=5, t=2, down=1):
    pos, time = Fraction(0), Fraction(0)
    while True:
        if pos + up >= h:
            v = time + (h - pos) / Fraction(up, t)
            return int(v) if v.denominator == 1 else float(v)
        pos, time = pos + up - down, time + t + 1


def check(h=41, up=5, t=2, down=1):
    clock = 0
    step = Fraction(up, t * 100)
    pos = Fraction(0)
    while clock < 10 ** 7:
        for _ in range(t * 100):
            pos += step
            clock += 1
            if pos >= h:
                return clock // 100 if clock % 100 == 0 else clock / 100
        pos -= down
        clock += 100
    return None
